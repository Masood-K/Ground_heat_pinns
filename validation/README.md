# Comparing predicted and measured temperatures

This workflow extracts the comparison step of the research Case 9 notebook from its training code and machine-specific paths. It calculates overall and depth-binned MAE, RMSE, and R². An optional plot shows predicted against measured temperature and prediction-minus-measurement residuals by depth.

## Try it without field data

From the repository root:

```bash
python validation/compare_temperatures.py validation/example_pairs.csv
python validation/compare_temperatures.py validation/example_pairs.csv --plot comparison.png
python -m unittest discover -s validation
```

The example is **synthetic** and its numbers are not research results. Computing metrics only requires Python. Plotting also requires Matplotlib (included in the project's `requirements.txt`).

## Use your own comparison export

Supply one CSV row per observation, with the corresponding model prediction already evaluated at the same time and depth:

| Column | Meaning |
| --- | --- |
| `time` | Numeric time coordinate, in hours or normalized units, consistent throughout the file. The evaluator does not rescale it or use it to align rows. |
| `depth` | Observation depth in metres. Convert normalized depths first if applicable. |
| `experimental_T` | Measured temperature in °C. |
| `predicted_T` | Predicted temperature in °C. |

These names match the original Case 9 comparison export. Extra columns are ignored. Depth-bin results include the number of observations; an undefined R² is reported as `null`. The evaluator neither generates predictions nor trains a model.

## What this does not reproduce

The project thesis reports **0.7298 °C MAE, 1.0730 °C RMSE, and R² = 0.7364** for its Newcastle field comparison. The Case 9 notebook used to develop this evaluation path is a **different, earlier run**. Its evaluation used a 1,000-row temperature sample and a trained checkpoint. Those exact inputs and the paired prediction exports are not included here. The synthetic CSV, the public Case 6 notebook, and the earlier Case 9 run are not evidence that the thesis metrics have been reproduced.

See the [main README](../README.md#field-validation-reported-in-the-thesis) for the thesis results and the public source study. A reproduction would additionally need the matching temperature observations, preprocessing and time scaling, and the exact model run or checkpoint.
