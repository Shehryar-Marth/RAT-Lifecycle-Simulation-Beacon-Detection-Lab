"""Offline educational analysis of synthetic network event logs."""
import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path


def summarize(path):
    groups = defaultdict(list)
    with Path(path).open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            timestamp = float(row["timestamp_s"])
            if not math.isfinite(timestamp):
                raise ValueError("Non-finite timestamp")
            groups[(row["source"], row["destination"])].append(timestamp)
    results = []
    for (source, destination), values in sorted(groups.items()):
        values.sort()
        intervals = [b - a for a, b in zip(values, values[1:])]
        mean = statistics.mean(intervals) if intervals else None
        deviation = statistics.pstdev(intervals) if intervals else None
        # A regular cadence is a triage signal, not a malware verdict.
        results.append({
            "source": source, "destination": destination,
            "events": len(values), "mean": mean, "deviation": deviation,
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    for row in summarize(args.csv_file):
        mean = "-" if row["mean"] is None else format(row["mean"], ".2f")
        deviation = "-" if row["deviation"] is None else format(row["deviation"], ".2f")
        print(f'{row["source"]} -> {row["destination"]}: '
              f'{row["events"]} events, mean={mean}s, std={deviation}s')


if __name__ == "__main__":
    main()
