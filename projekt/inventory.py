"""Ein Packmittel, wöchentliche Entscheidungen. Alle Mengen in Tausend Stück."""
from dataclasses import dataclass
from math import floor
import gymnasium as gym
import numpy as np
from gymnasium import spaces

# Noch unbekannte Teile der Nachfrage werden Woche für Woche aufgedeckt.
SHAPES = np.array([.60, .55, .60, .70, .80, 1.75])
Q_POS = .96
LAGS = (3, 4, 5)
LAG_PROB = (.20, .60, .20)
MU, SD = 20., 10.


@dataclass(frozen=True)
class Config:
    horizon: int = 52
    capacity: float = 150.
    initial_net: float = 60.
    initial_pipeline: tuple = (20., 20., 20., 0., 0.)
    p_notice: float = .02
    setup: float = 800.
    holding: float = 15.
    stockout: float = 250.
    scrap: float = 60.
    on_receipt: bool = False  # Zusatzversuch, Lagergrenze am Wareneingang
    fixed_version: bool = False  # Zusatzversuch, Altversion vor Ankündigung fixiert
    long_lead: bool = False  # Zusatzversuch, Restlaufzeiten bis acht Wochen

    def __post_init__(self):
        if self.horizon < 1 or not 0 <= self.p_notice <= 1 or self.capacity <= 0:
            raise ValueError("Ungültiger Horizont, Kapazität oder Wechselwahrscheinlichkeit")
        if len(self.initial_pipeline) != 5 or min(self.initial_pipeline) < 0:
            raise ValueError("Fünf nichtnegative Liefermengen erforderlich")
        if self.initial_net + (0 if self.on_receipt else sum(self.initial_pipeline)) > self.capacity:
            raise ValueError("Anfangsposition überschreitet Kapazität")
        if min(self.setup, self.holding, self.stockout, self.scrap) < 0:
            raise ValueError("Kosten müssen nichtnegativ sein")


@dataclass(frozen=True)
class Scenario:
    demand: np.ndarray
    forecasts: np.ndarray
    lead_draw: np.ndarray
    countdown: np.ndarray

    @classmethod
    def sample(cls, rng, config):
        """Exogene Pfade vorab ziehen, auch für Wochen ohne Bestellung."""
        n = config.horizon
        parts = rng.gamma(SHAPES, size=(n+5, 6))
        cumulative = parts.cumsum(axis=1)
        live = rng.random(n) < Q_POS
        demand = live * cumulative[:n, -1] * (MU / (Q_POS * SHAPES.sum()))
        # F[t,h] ist der bedingte Erwartungswert für Woche t+h. Kein Zugriff
        # auf künftige Stufen der Prognose oder die tatsächliche Nachfrage.
        expectations = MU / SHAPES.sum() * (cumulative + (SHAPES.sum() - SHAPES.cumsum()))
        forecasts = np.column_stack([expectations[h:h+n+1, 4-h] for h in range(5)])
        lag = rng.choice(LAGS, size=n, p=LAG_PROB)
        notice = rng.random(n+1) < config.p_notice
        tau = np.zeros(n+1, dtype=int)
        for i in range(n+1):
            if i and tau[i-1] > 1:
                tau[i] = tau[i-1]-1
            elif notice[i]:
                tau[i] = 4
        return cls(demand, forecasts, lag, tau)


def squash(x, scale):
    return x / (scale + abs(x))


class RocheInventoryEnv(gym.Env):
    """Rolling-horizon Environment. Beobachtung direkt nach Wareneingang.

    0 Netto, 1..5 Pipeline, 6..10 F0..F4, 11 Countdown,
    12 Bestandsposition, 13 Reichweite als Saldo, 14 erwarteter Altbestand.
    Die letzten drei Merkmale sind deterministisch aus den ersten ableitbar.
    """
    metadata = {"render_modes": []}

    def __init__(self, config=Config()):
        super().__init__()
        self.cfg = config
        self.observation_space = spaces.Box(-1., 1., (15,), dtype=np.float32)
        self.action_space = spaces.Discrete(7)
        self.t = config.horizon

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        self.path = (options or {}).get("scenario")
        if self.path is None:
            self.path = Scenario.sample(self.np_random, self.cfg)
        self.t = 0
        self.net = self.cfg.initial_net
        self.pipeline = list(self.cfg.initial_pipeline) + [0.] * (3 if self.cfg.long_lead else 0)
        self.deferred = 0.
        self.arrival = 0.
        self.cost = 0.
        self.ontime = self.total = 0.
        self.stops = 0
        return self._observe(), {"position": self.position, "max_action": self.max_action}

    @property
    def position(self):
        return self.net + sum(self.pipeline)

    @property
    def max_action(self):
        if self.cfg.on_receipt:
            return 6
        room = self.cfg.capacity - self.position
        return min(6, max(0, floor((room + 1e-9)/10)))

    @property
    def tau(self):
        return int(self.path.countdown[self.t])

    @property
    def forecast(self):
        return self.path.forecasts[self.t]

    @property
    def expected_scrap(self):
        k = self.tau
        if k == 0:
            return 0.
        return max(0., self.net + sum(self.pipeline[:k-1]) - sum(self.forecast[:k]))

    def _observe(self):
        f, pos = self.forecast, self.position
        # Für die unveränderten Netze sind im Lieferzeit-Stresstest ab
        # fünf Wochen nur die aufsummierten Mengen sichtbar.
        visible = self.pipeline[:4]+[sum(self.pipeline[4:])] if self.cfg.long_lead else self.pipeline
        return np.array([squash(self.net, 60),
                         *(squash(p, 40) for p in visible),
                         *(squash(v-MU, 18) for v in f), self.tau/4.,
                         squash(pos-115., 30), squash(pos-sum(f), 30),
                         squash(self.expected_scrap, 30)], dtype=np.float32)

    def step(self, action):
        if self.t >= self.cfg.horizon:
            raise gym.error.ResetNeeded("Vor dem nächsten Schritt reset() aufrufen")
        if not self.action_space.contains(action):
            raise ValueError(f"Ungültige Aktion {action}")
        t, c, path = self.t, self.cfg, self.path
        start, pos, pipeline, tau = self.net, self.position, tuple(self.pipeline), self.tau
        # Im Basislauf reservieren wir Platz für alle Zuläufe.
        # Im Zusatzversuch fallen die Kosten der letzten Verschiebung in t an.
        deferred = self.deferred
        # Eine vor der Ankündigung bestellte Lieferung mit Laufzeit >= 4
        # ist im Stressfall schon mit der alten Version bedruckt.
        old = 0.
        if tau == 4 and c.fixed_version:
            old = sum(self.pipeline[3:])
            for k in range(3,len(self.pipeline)):
                self.pipeline[k] = 0.
        qty = min(self.max_action, int(action))*10
        lag = 0
        if qty:
            # Für das Überholverbot zählen nur noch tatsächlich erwartete Mengen.
            # Der frühere Stand 'pipeline' bleibt als Protokoll der Beobachtung erhalten.
            last = max((i for i, x in enumerate(self.pipeline, 1) if x > 0), default=0)
            lag = max(int(path.lead_draw[t]), last)
            if not 1 <= lag <= len(self.pipeline):
                raise ValueError("Lieferzeit ausserhalb der Pipeline")
            self.pipeline[lag-1] += qty

        # Alte Rückstände haben Vorrang. Ein neuer Auftrag darf nur aus
        # dem nach Bedienung der Rückstände noch verfügbaren Bestand schöpfen.
        demand = float(path.demand[t])
        filled = min(demand, max(0., start))
        self.net -= demand
        backlog = max(0., -self.net)
        physical = max(0., self.net)
        self.total += demand
        self.ontime += filled
        self.stops += int(backlog > 0)
        # Versionswechsel an der Wochengrenze, vor dem nächsten Wareneingang.
        # Anlieferungen ab Stichtag haben die neue Version. Abrechnung in t.
        scrap = physical if tau == 1 else 0.
        self.net -= scrap
        scrap += old
        fees = dict(order_chf=c.setup*int(qty > 0), holding_chf=c.holding*(physical+deferred),
                    backlog_chf=c.stockout*backlog, scrap_chf=c.scrap*scrap)
        cost = sum(fees.values())
        self.cost += cost
        info = dict(week=t+1, net_start=start, receipt=self.arrival, position=pos,
                    requested=int(action)*10, order=qty, lead_draw=int(path.lead_draw[t]),
                    lead=lag, demand=demand, on_time=filled, inventory=physical,
                    backlog=backlog, net_end=self.net, stockout=int(backlog > 0),
                    otif=int(filled >= demand) if demand > 0 else None,
                    service_level=self.ontime/self.total if self.total else 1.,
                    countdown=tau, change=int(tau == 1), scrap=scrap,
                    total_chf=cost, cumulative_chf=self.cost, **fees)
        if c.on_receipt or c.fixed_version or c.long_lead:
            info.update(deferred=deferred, obsolete_incoming=old)
        info.update({f"p{i}": x for i, x in enumerate(pipeline, 1)})
        info.update({f"f{i}": float(x) for i, x in enumerate(self.forecast)})
        # Nächste Beobachtung enthält genau die in t+1 fällige Lieferung.
        self.t += 1
        self.arrival = self.pipeline.pop(0)
        self.pipeline.append(0.)
        self.deferred = 0.
        if c.on_receipt:
            # Erst beim Eingang begrenzen. Überschuss bleibt beim Lieferanten,
            # kostet eine Lagerwoche und wird in der Folgewoche erneut angeboten.
            # Der Lieferant garantiert die gültige Version bei Annahme.
            self.deferred = max(0.,self.net + self.arrival - c.capacity)
            self.arrival -= self.deferred
            self.pipeline[0] += self.deferred
        self.net += self.arrival
        return self._observe(), -cost/1000., False, self.t == c.horizon, info
