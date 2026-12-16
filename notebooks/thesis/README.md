# Ground heat thesis results

Six saved simulation plots from Chapter 3 of *Multi-Physics Informed Neural Networks in Urban Spaces* (RWTH Aachen, October 2025). Each pair shows **temperature by depth at the end of the run** and **temperature over time at four depths**. The plots are model predictions; the field-validation results are [reported separately](../../README.md#field-validation-reported-in-the-thesis).

| Experiment | See the plots | Open the code |
| --- | --- | --- |
| 456-hour stepped heating | [Figures 3.3–3.4](#set-i-case-2) | [Set I Case 2 notebook](set-i-case-2-stepped-heating.ipynb) |
| 72 hours, constant surface | [Figures 3.7–3.8](#set-ii-case-1) | [Set II Case 1 notebook](set-ii-case-1-constant-surface.ipynb) |
| 72 hours, daily-varying surface | [Figures 3.9–3.10](#set-ii-case-2) | [Set II Case 2 notebook](set-ii-case-2-daily-surface.ipynb) |

## Set I Case 2

**456 hours · stepped heating · daily-varying surface temperature**

Three heating periods step from **50 W to 30 W to 10 W**. The depth profile shows the simulated temperature at the end of 456 hours. The time series tracks four depths, including 0.85 m near the heater.

| Figure 3.3 · Final temperature by depth | Figure 3.4 · Temperature over time |
| --- | --- |
| [![Figure 3.3: final simulated soil temperature by depth](figures/figure-3-3-depth-profile.png)](figures/figure-3-3-depth-profile.png) | [![Figure 3.4: simulated temperatures over time at four depths](figures/figure-3-4-temperature-over-time.png)](figures/figure-3-4-temperature-over-time.png) |

[Open the Set I Case 2 notebook](set-i-case-2-stepped-heating.ipynb) · Click either plot for the full-size image.

## Set II Case 1

**72 hours · repeated 30 W pulses · constant surface temperature**

The modeled surface stays at **18 °C**. The plots show how the internal heating pulses change the temperature below that fixed surface.

| Figure 3.7 · Final temperature by depth | Figure 3.8 · Temperature over time |
| --- | --- |
| [![Figure 3.7: final simulated soil temperature by depth](figures/figure-3-7-depth-profile.png)](figures/figure-3-7-depth-profile.png) | [![Figure 3.8: simulated temperatures over time at four depths](figures/figure-3-8-temperature-over-time.png)](figures/figure-3-8-temperature-over-time.png) |

[Open the Set II Case 1 notebook](set-ii-case-1-constant-surface.ipynb) · Click either plot for the full-size image.

## Set II Case 2

**72 hours · repeated 30 W pulses · daily-varying surface temperature**

The modeled surface temperature follows a **24-hour cycle**. The time series shows how the daily surface variation and the heating pulses appear at different depths.

| Figure 3.9 · Final temperature by depth | Figure 3.10 · Temperature over time |
| --- | --- |
| [![Figure 3.9: final simulated soil temperature by depth](figures/figure-3-9-depth-profile.png)](figures/figure-3-9-depth-profile.png) | [![Figure 3.10: simulated temperatures over time at four depths](figures/figure-3-10-temperature-over-time.png)](figures/figure-3-10-temperature-over-time.png) |

[Open the Set II Case 2 notebook](set-ii-case-2-daily-surface.ipynb) · Click either plot for the full-size image.

## Run the notebooks

```bash
python -m pip install -r requirements.txt
jupyter lab notebooks/thesis
```

Run those commands from the repository root, then open a case notebook. Leave `PRESET = "quick"` for a short training and plotting run. Switch to `"research"` for the recovered training budget and sample counts. Both start from fresh weights and may produce different curves from the saved thesis plots. The two 72-hour notebooks also use different training settings, so their outputs are not a controlled comparison of only the surface temperature.

## Figure coverage

- **3.3–3.4 and 3.7–3.10:** Saved thesis plots and the corresponding simulation notebooks are available above.
- **3.1–3.2:** The recovered setup is available privately, but that run's saved curves differ from the thesis.
- **3.5–3.6:** The experimental comparison plots remain in the thesis. The exact processed temperature sample and model checkpoint were not recovered. See the [reported field metrics](../../README.md#field-validation-reported-in-the-thesis) or try the [temperature evaluator](../../validation/README.md) with its synthetic example.
