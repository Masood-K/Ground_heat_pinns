# Thesis simulation experiments

These are three recovered notebooks for Chapter 3 of *Multi-Physics Informed Neural Networks in Urban Spaces* (RWTH Aachen, October 2025). The six plots below are saved simulation outputs matched to the thesis PDF. They are not field measurements, and retraining these notebooks does not guarantee identical curves.

| Experiment | Heating and surface condition | Thesis figures |
| --- | --- | --- |
| [Set I, Case 2: 456-hour stepped heating](set-i-case-2-stepped-heating.ipynb) | 50 W, 30 W, then 10 W; daily-varying surface temperature | [3.3–3.4](#figures-3334) |
| [Set II, Case 1: 72-hour heating with a constant surface temperature](set-ii-case-1-constant-surface.ipynb) | repeated 30 W pulses; constant surface temperature | [3.7–3.8](#figures-3738) |
| [Set II, Case 2: 72-hour heating with a daily-varying surface temperature](set-ii-case-2-daily-surface.ipynb) | repeated 30 W pulses; daily-varying surface temperature | [3.9–3.10](#figures-39310) |

## Run the code

From the repository root, install the [dependencies](../../requirements.txt) with `python -m pip install -r requirements.txt`, then open a notebook under `notebooks/thesis` in JupyterLab. Start with `PRESET = "quick"` to test training and plotting without any external data or weights. `"research"` uses the recovered training budget and sample counts, but starts from fresh weights. The original PDE, material coefficients, heating schedules and boundary conditions are preserved. No checkpoints or field data are bundled.

## What isn't reproduced here

- **Figures 3.1–3.2 (Set I, Case 1):** The recovered notebook has the 456-hour setup, but its saved curves differ from the thesis.
- **Figures 3.5–3.6 (field comparison):** We found evaluation and heatmap code but not the exact saved plots, the preprocessed temperature sample, or the matching checkpoint. See the [reported thesis metrics](../../README.md#field-validation-reported-in-the-thesis) and the [standalone temperature evaluator](../../validation/README.md).

## Figures 3.3–3.4

[Set I, Case 2: 456-hour stepped heating](set-i-case-2-stepped-heating.ipynb)

![Figure 3.3: final simulated soil temperature by depth](figures/figure-3-3-depth-profile.png)

![Figure 3.4: simulated temperatures over time at four depths](figures/figure-3-4-temperature-over-time.png)

## Figures 3.7–3.8

[Set II, Case 1: 72-hour heating with a constant surface temperature](set-ii-case-1-constant-surface.ipynb)

![Figure 3.7: final simulated soil temperature by depth](figures/figure-3-7-depth-profile.png)

![Figure 3.8: simulated temperatures over time at four depths](figures/figure-3-8-temperature-over-time.png)

## Figures 3.9–3.10

[Set II, Case 2: 72-hour heating with a daily-varying surface temperature](set-ii-case-2-daily-surface.ipynb)

![Figure 3.9: final simulated soil temperature by depth](figures/figure-3-9-depth-profile.png)

![Figure 3.10: simulated temperatures over time at four depths](figures/figure-3-10-temperature-over-time.png)
