"""Score paired temperature observations and PINN predictions in degrees Celsius."""

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

FIELDS = ("time", "depth", "experimental_T", "predicted_T")
DEPTH_EDGES = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)


def read_pairs(path):
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not set(FIELDS).issubset(reader.fieldnames or ()):
            raise ValueError(f"CSV must contain: {', '.join(FIELDS)}")
        rows = []
        for row in reader:
            try:
                values = tuple(float(row[key]) for key in FIELDS)
            except (TypeError, ValueError):
                raise ValueError(f"CSV line {reader.line_num}: all four fields must be numeric") from None
            if not all(map(math.isfinite, values)) or values[1] < 0:
                raise ValueError(f"CSV line {reader.line_num}: expected finite values and nonnegative depth")
            rows.append(values)
    if not rows:
        raise ValueError("CSV contains no paired observations")
    return rows


def metrics(rows):
    observed = [row[2] for row in rows]
    errors = [row[3] - row[2] for row in rows]
    n = len(errors)
    mean = math.fsum(observed) / n
    sse = math.fsum(error ** 2 for error in errors)
    sst = math.fsum((value - mean) ** 2 for value in observed)
    return {
        "samples": n,
        "mae_c": math.fsum(map(abs, errors)) / n,
        "rmse_c": math.sqrt(sse / n),
        "r2": 1.0 - sse / sst if n >= 2 and sst > 0 else None,
    }


def summarize(rows):
    groups = defaultdict(list)
    for row in rows:
        depth = row[1]
        for low, high in zip(DEPTH_EDGES, DEPTH_EDGES[1:]):
            if low < depth <= high or low == depth == 0:
                label = f"{'[' if low == 0 else '('}{low:.1f}, {high:.1f}]"
                groups[label].append(row)
                break
        else:
            groups[">1.0"].append(row)
    return {
        "overall": metrics(rows),
        "by_depth_m": {label: metrics(groups[label]) for label in sorted(groups)},
    }


def plot_pairs(rows, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    _, depth, measured, predicted = zip(*rows)
    low, high = min(min(measured), min(predicted)), max(max(measured), max(predicted))
    if low == high:
        low, high = low - 0.5, high + 0.5
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    left.scatter(measured, predicted, s=12, alpha=0.55)
    left.plot([low, high], [low, high], "--", color="#64748b")
    left.set(xlabel="Measured temperature (°C)", ylabel="Predicted temperature (°C)",
             title="Paired measurements and predictions", xlim=(low, high), ylim=(low, high))
    right.scatter([p - m for m, p in zip(measured, predicted)], depth, s=12, alpha=0.55)
    right.axvline(0, linestyle="--", color="#64748b")
    right.invert_yaxis()
    right.set(xlabel="Prediction minus measurement (°C)", ylabel="Depth (m)",
              title="Residuals by depth")
    fig.savefig(path, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path, help="Paired CSV in the Case 9 export format")
    parser.add_argument("--plot", type=Path, help="Optional output PNG (requires matplotlib)")
    args = parser.parse_args()
    if args.plot is not None and (
        args.plot.suffix.lower() != ".png" or args.plot.resolve() == args.pairs.resolve()
    ):
        parser.error("--plot must be a separate .png file")
    try:
        rows = read_pairs(args.pairs)
        result = summarize(rows)
        if args.plot is not None:
            plot_pairs(rows, args.plot)
    except (OSError, ValueError, OverflowError, ImportError) as error:
        parser.exit(2, f"error: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
