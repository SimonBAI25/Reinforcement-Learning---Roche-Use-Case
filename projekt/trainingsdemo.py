"""PPO erneut trainieren und Modellstände für die manuelle Präsentation sichern."""
from pathlib import Path

from train import Track, train

RUN = "receipt_ppo_B_250_742"
ROOT = Path(__file__).resolve().parent


class Snapshots(Track):
    """Nach den Updates speichern. 0 bezeichnet die zufällige Initialisierung."""

    def capture(self):
        path = self.model_dir / f"stand_{self.num_timesteps:06d}"
        self.model.save(path)

    def _on_rollout_start(self):
        if self.num_timesteps % 52_000 == 0 or self.num_timesteps in (2080, 10400, 20800):
            self.capture()
        super()._on_rollout_start()

    def _on_training_end(self):
        self.capture()
        super()._on_training_end()


def repeat(output):
    output.mkdir(exist_ok=False, parents=True)
    train("B", stockout=250., seed=742, receipt=True, output=output, tracker=Snapshots)


def read_model(folder, step):
    from stable_baselines3 import PPO
    return PPO.load(folder / f"stand_{step:06d}.zip", device="cpu")


def export(folder):
    """Modellwahl aus der Validierung, dann Wiedergabe einer fixen Beobachtung."""
    import copy
    import csv
    import torch
    import numpy as np
    from stable_baselines3 import PPO
    from inventory import Config, RocheInventoryEnv
    from review import BURN, config, scenarios
    from lernbeispiel import evaluate_week
    from train import validation

    torch.set_num_threads(1)
    with (ROOT / "results" / f"{RUN}_valid.csv").open() as f:
        costs = {int(row["steps"]): float(row["mean_chf"]) for row in csv.DictReader(f)}
    best = min(costs, key=costs.get)
    selected = read_model(folder, best)
    ref = PPO.load(ROOT / "models" / f"{RUN}.zip", device="cpu")
    if best != ref.num_timesteps or best != selected.num_timesteps:
        raise ValueError("Modellauswahl weicht von der Abgabe ab")
    for name, weight in ref.policy.state_dict().items():
        if not torch.equal(weight, selected.policy.state_dict()[name]):
            raise ValueError(f"Gewichte abweichend bei {name}")

    # Das erste Testjahr aus Folien 5 und 6. Nur der Vorlauf nutzt das ausgewählte
    # Referenzmodell. Ab der Messwoche 1 trifft jeder Stand eigene Entscheidungen.
    seed = 6_000_000
    base = RocheInventoryEnv(config("eingang"))
    start = base.reset(seed=seed, options={"scenario": scenarios("eingang", [seed])[0]})[0]
    for _ in range(BURN):
        act, _ = ref.predict(start, deterministic=True)
        start = base.step(int(act))[0]
    demo_steps = [0, min(costs), best]
    snapshots = []
    for step in [0, 2080, 10400, 20800, *costs]:
        model = read_model(folder, step)
        if model.num_timesteps != step:
            raise ValueError("Schrittzahl und Dateiname stimmen nicht überein")
        probs, _ = evaluate_week(model, start[None, :])
        row = dict(step=step, probabilities=probs[0].tolist())
        if step in costs or step == 0:
            chf, _ = validation(model, Config(on_receipt=True))
            if step in costs:
                np.testing.assert_allclose(chf, costs[step], rtol=0., atol=.00001)
            row["validation_chf"] = round(chf, 2)
        if step in demo_steps:
            env = copy.deepcopy(base)
            obs = start.copy()
            row["weeks"] = []
            for week in range(1, 6):
                act, _ = model.predict(obs, deterministic=True)
                obs, reward, _, _, info = env.step(int(act))
                row["weeks"].append(dict(
                    week=week, order=int(info["order"]*1000),
                    demand=round(info["demand"]*1000), net=round(info["net_end"]*1000),
                    cost_chf=round(info["total_chf"], 2), reward_train=round(reward*.1, 5)))
        snapshots.append(row)
    return dict(run=RUN, seed=seed, warmup=BURN, stock=round(base.net*1000),
                inbound=round(sum(base.pipeline)*1000), forecast_w5=round(base.forecast[-1]*1000),
                demo_steps=demo_steps, selected_step=best, snapshots=snapshots)


def check_demo(published, actual):
    """Abgleich mit Standalone-HTML und dem durch den Abschlussbericht geprüften Beispiel."""
    import csv
    import json
    import numpy as np

    html = (ROOT.parent / "vortrag/Praesentation.html").read_text(encoding="utf-8")
    embedded, _ = json.JSONDecoder().raw_decode(html.split("const demoData=", 1)[1])
    if embedded != published:
        raise ValueError("Eingebettete Daten weichen von trainingsdemo.json ab")
    for saved, replay in zip(published["snapshots"], actual["snapshots"], strict=True):
        # Je nach CPU sind kleine Rundungsabweichungen der Softmax-Funktion möglich.
        np.testing.assert_allclose(saved["probabilities"], replay["probabilities"],
                                   rtol=1e-5, atol=1e-7)
        replay["probabilities"] = saved["probabilities"]
    if published != actual:
        raise ValueError("Die Daten der Präsentation weichen von der Auswertung ab")
    rows = [s for s in published["snapshots"] if s["step"] in published["demo_steps"]]
    with (ROOT / "vergleich/lernbeispiel.csv").open() as f:
        reference = list(csv.DictReader(f))[:5]
    for row in rows:
        np.testing.assert_equal(10_000 * np.argmax(row["probabilities"]), row["weeks"][0]["order"])
        for week, ref in zip(row["weeks"], reference, strict=True):
            np.testing.assert_equal(week["demand"], round(1000 * float(ref["demand"])))
            if row["step"] == published["selected_step"]:
                np.testing.assert_equal(week["net"], round(1000 * float(ref["remaining"])))
                np.testing.assert_equal(week["order"], round(1000 * float(ref["order"])))
                np.testing.assert_equal(week["reward_train"], round(float(ref["r_train"]), 5))


def main():
    import argparse
    import json
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("ordner", nargs="?", type=Path, default=ROOT / "lokal" / "trainingsdemo")
    option = cli.add_mutually_exclusive_group()
    option.add_argument("--auswerten", action="store_true", help="Vorhandenen Trainingslauf auswerten")
    option.add_argument("--pruefen", action="store_true", help="Gespeicherte Stände der Abgabe prüfen")
    args = cli.parse_args()
    if args.pruefen:
        published = json.loads((ROOT / "vergleich/trainingsdemo.json").read_text())
        actual = export(ROOT / "trainingsstaende")
        check_demo(published, actual)
        print("14 Modellstände und 10 Validierungspunkte geprüft. Gewichte des besten Stands identisch.")
        return
    if not args.auswerten:
        repeat(args.ordner)
    for suffix in ("train", "valid"):
        name = f"{RUN}_{suffix}.csv"
        if (args.ordner / "results" / name).read_text() != (ROOT / "results" / name).read_text():
            raise ValueError(f"{name} weicht von der Abgabe ab")
    data = export(args.ordner / "models")
    out = args.ordner / "trainingsdemo.json"
    out.write_text(json.dumps(data, indent=2) + "\n")
    print("Beide CSV-Dateien und die Modellgewichte stimmen mit der Abgabe überein.", out)


if __name__ == "__main__":
    main()
