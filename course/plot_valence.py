"""Plot recorded memory valence against simulation time."""

import argparse
import json
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from statistics import mean, stdev


def read_scores(paths, persona, messages, start, end, simulation_date=None):
    scores = defaultdict(list)
    first_day = None
    for path in paths:
        logs = sorted(path.glob("*/run.jsonl")) if path.is_dir() else [path]
        if not logs:
            raise ValueError(f"No run.jsonl files found under {path}")
        for log in logs:
            with log.open(encoding="utf-8-sig") as stream:
                for line in stream:
                    if not line.strip():
                        continue
                    record = json.loads(line)
                    sim_time = record.get("sim_time")
                    if not sim_time:
                        continue
                    day = date.fromisoformat(sim_time[:10])
                    first_day = day if first_day is None else min(first_day, day)
                    if record.get("persona") != persona or record.get("msg") not in messages:
                        continue
                    timestamp = datetime.fromisoformat(sim_time.replace("Z", "+00:00"))
                    hour_minute = timestamp.strftime("%H:%M")
                    if start <= hour_minute <= end:
                        scores[timestamp].append(record["valence"])
    selected_day = simulation_date or first_day
    return {timestamp: values for timestamp, values in scores.items()
            if timestamp.date() == selected_day}, selected_day


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--series", action="append", nargs="+", required=True,
        metavar="VALUE", help="Label, persona name, then one or more run.jsonl paths",
    )
    parser.add_argument("--start", default="00:00", help="First simulated minute (HH:MM)")
    parser.add_argument("--end", default="23:59", help="Last simulated minute (HH:MM)")
    parser.add_argument("--date", type=date.fromisoformat,
                        help="Simulation date (YYYY-MM-DD). Defaults to the first logged day.")
    parser.add_argument("--kind", choices=["event", "thought", "chat", "all"], default="all")
    parser.add_argument("--output", type=Path, default=Path("valence.png"))
    args = parser.parse_args()
    if any(len(series) < 3 for series in args.series):
        parser.error("Each --series needs a label, a persona name, and at least one log path.")
    try:
        start, end = [
            datetime.strptime(value, "%H:%M").strftime("%H:%M")
            for value in (args.start, args.end)
        ]
    except ValueError as error:
        parser.error(str(error))
    if start > end:
        parser.error("--start must be at or before --end.")

    import matplotlib.dates as dates
    import matplotlib.pyplot as plt

    kinds = ["event", "thought", "chat"] if args.kind == "all" else [args.kind]
    messages = {f"add_{kind}" for kind in kinds}
    figure, axis = plt.subplots(figsize=(10, 5), layout="constrained")
    for label, persona, *paths in args.series:
        try:
            scores, selected_day = read_scores(
                map(Path, paths), persona, messages, start, end, args.date,
            )
        except (OSError, ValueError) as error:
            parser.error(f"{label}: {error}")
        if not scores:
            print(f"{label}: no matching records, sample standard deviation unavailable")
            continue
        timestamps = sorted(scores)
        axis.plot(
            timestamps, [mean(scores[t]) for t in timestamps],
            marker="o", markersize=4, linewidth=1, label=label,
        )
        raw_scores = [score for values in scores.values() for score in values]
        count = len(raw_scores)
        print(f"{label}: {count} records across {len(timestamps)} simulation times on {selected_day}")
        print(f"{label}: mean valence = {mean(raw_scores):.3f}")
        if count >= 2:
            print(f"{label}: sample standard deviation = {stdev(raw_scores):.3f}")
        else:
            print(f"{label}: sample standard deviation requires at least two scores")

    if not axis.lines:
        parser.error("No matching valence records to plot.")
    axis.axhline(0, color="gray", linewidth=0.8)
    axis.set(xlabel="Simulation time", ylabel="Mean valence at each timestamp", ylim=(-10.5, 10.5))
    axis.xaxis.set_major_formatter(dates.DateFormatter("%H:%M"))
    axis.legend()
    figure.savefig(args.output, dpi=180)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
