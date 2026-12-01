import argparse
from datetime import date, time
from math import sqrt
from pathlib import Path
from statistics import mean, variance
from plot_valence import read_scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path, help="Simulation log folder or run.jsonl file")
    parser.add_argument("--first", default="Dolores Abernathy")
    parser.add_argument("--second", default="Maeve Millay")
    parser.add_argument("--date", type=date.fromisoformat, help="Simulation date (YYYY-MM-DD)")
    parser.add_argument("--start", default=time(8), type=time.fromisoformat,
                        help="First simulated minute to include (default: 08:00)")
    parser.add_argument("--end", default=time(8, 29), type=time.fromisoformat,
                        help="Last simulated minute to include (default: 08:29)")
    parser.add_argument("--kind", choices=("all", "event", "thought", "chat"), default="all")
    args = parser.parse_args()
    start, end = args.start.strftime("%H:%M"), args.end.strftime("%H:%M")
    if start > end:
        parser.error("--start must be at or before --end.")

    kinds = ("event", "thought", "chat") if args.kind == "all" else (args.kind,)
    messages = {f"add_{kind}" for kind in kinds}
    groups = []
    for persona in (args.first, args.second):
        try:
            scores, day = read_scores([args.run], persona, messages, start, end, args.date)
        except (OSError, ValueError) as error:
            parser.error(str(error))
        values = [value for entries in scores.values() for value in entries]
        if len(values) < 2:
            parser.error(f"{persona} needs at least two scores in this window, found {len(values)}.")
        groups.append((len(values), mean(values), variance(values)))

    for persona, (count, average, spread) in zip((args.first, args.second), groups):
        print(f"{persona}: n={count}, mean={average:.3f}, sd={sqrt(spread):.3f}")

    (n_first, mean_first, var_first), (n_second, mean_second, var_second) = groups
    pooled_sd = sqrt(
        ((n_first - 1) * var_first + (n_second - 1) * var_second) / (n_first + n_second - 2)
    )
    if pooled_sd == 0:
        parser.error("Cohen's d is undefined because the pooled standard deviation is zero.")
    print(f"Cohen's d: {(mean_first - mean_second) / pooled_sd:.3f}")


if __name__ == "__main__":
    main()
