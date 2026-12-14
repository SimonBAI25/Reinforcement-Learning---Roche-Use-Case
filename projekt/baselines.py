"""Parametrische Vergleichspolitiken. Entscheidungen nur aus sichtbaren Daten."""
from dataclasses import asdict, dataclass
from math import ceil, sqrt
from statistics import NormalDist
from inventory import MU, SD, LAGS, LAG_PROB, Q_POS, SHAPES, Config, RocheInventoryEnv

Z95 = NormalDist().inv_cdf(.95)
SAP_S = MU * 4 + Z95 * sqrt(4 * SD**2 + .4 * MU**2)
REMAINING = (SHAPES.sum() - SHAPES.cumsum()[:5])[::-1]


@dataclass(frozen=True)
class SAP:
    lot: int
    def __call__(self, env):
        return self.lot // 10 if env.position <= SAP_S else 0


def lead_time_moments(env):
    """Erwartung und Standardabweichung des Bedarfs bis zum Eingang.

    3..5 Wochen, ohne Überholen. Gesetz der totalen Varianz, inklusive
    Nullwochen und Prognoseunsicherheit je Horizont.
    """
    f = env.forecast
    last = max((i for i,v in enumerate(env.pipeline,1) if v > 0), default=0)
    means, variances = [0.], [0.]
    for x,k in zip(f,REMAINING):
        means.append(means[-1] + x)
        variances.append(variances[-1] + (16*k + (1-Q_POS)*x*x)/Q_POS)
    lags = [max(i,min(last,5)) for i in LAGS]  # P5+ im Lieferzeit-Stresstest
    m = sum(p * means[l] for l,p in zip(lags,LAG_PROB))
    v = sum(p * (variances[l] + (means[l]-m)**2) for l,p in zip(lags,LAG_PROB))
    return m, sqrt(v)


@dataclass(frozen=True)
class Forecast:
    service: float
    gap: int

    def __call__(self, env):
        mean, sd = lead_time_moments(env)
        # Geplante Vernichtung reduziert die nutzbare Bestandsposition.
        s = mean + NormalDist().inv_cdf(self.service) * sd + env.expected_scrap
        if env.position > s:
            return 0
        return min(6, ceil((s + self.gap - env.position) / 10))


def tune(seeds, cfg=Config()):
    """Minimale mittlere Validierungskosten je Familie. Keine Test-Seeds."""
    env = RocheInventoryEnv(cfg)
    winners, records = {}, []
    grid = {"SAP": [SAP(q) for q in range(10,61,10)],
            "Forecast": [Forecast(p,d) for p in (.8,.85,.90,.95,.975,.99)
                         for d in (0,10,20,30,40,50)]}
    for family, candidates in grid.items():
        best = float("inf")
        for rule in candidates:
            costs = []
            for seed in seeds:
                env.reset(seed=seed)
                for _ in range(cfg.horizon):
                    env.step(rule(env))
                costs.append(env.cost)
            score = sum(costs)/len(costs)
            records.append(dict(policy=family, **asdict(rule), mean_chf=score))
            if score < best:
                best, winners[family] = score, rule
    return winners, records
