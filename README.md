# Ground Heat PINNs

**A PyTorch model for heat transfer in layered soil**  
Peerulla Masood Khan Patan · RWTH Aachen University research project

**0.73 °C mean absolute error** against Newcastle field measurements, as [reported in the thesis](#field-validation-reported-in-the-thesis).

[View all six thesis figures](notebooks/thesis/README.md) · [Run the starter notebook](notebooks/start-here.ipynb) · [See the model schematic](assets/ground-heat-overview.svg)

[![Figure 3.4: simulated soil temperatures at four depths during the 456-hour heating experiment.](notebooks/thesis/figures/figure-3-4-temperature-over-time.png)](notebooks/thesis/README.md#set-i-case-2)

*The red line tracks 0.85 m depth, closest to the heater. The shaded periods mark 50 W, 30 W and 10 W inputs. These curves are simulation results; the field error above comes from a separate validation run.*

## Three experiments, six figures

| Experiment | Results | Code |
| :--- | :--- | :--- |
| **456 h** · Three heating levels | [Figures 3.3–3.4](notebooks/thesis/README.md#set-i-case-2) | [Set I · Case 2](notebooks/thesis/set-i-case-2-stepped-heating.ipynb) |
| **72 h** · Constant surface temperature | [Figures 3.7–3.8](notebooks/thesis/README.md#set-ii-case-1) | [Set II · Case 1](notebooks/thesis/set-ii-case-1-constant-surface.ipynb) |
| **72 h** · Daily-varying surface temperature | [Figures 3.9–3.10](notebooks/thesis/README.md#set-ii-case-2) | [Set II · Case 2](notebooks/thesis/set-ii-case-2-daily-surface.ipynb) |

## What the model does

The network predicts temperature from depth and time. Its training loss penalizes violations of the heat equation and the initial and boundary conditions. This is the thermal component of a proposed multiphysics model; it does not jointly solve for unsaturated water flow.

## Field validation reported in the thesis

The model had a **mean absolute temperature error of 0.73 °C** against measurements from an instrumented soil column in Newcastle. The largest discrepancies were near the heater, including the peak response around 0.85 m depth.

**MAE:** 0.7298 °C · **RMSE:** 1.0730 °C · **R²:** 0.7364

Source: Section 3.2 of my research project thesis, *Multi-Physics Informed Neural Networks in Urban Spaces*. The public notebooks and synthetic evaluation example do not reproduce the field run.

Field reference: [Yildiz & Stirling, *Ground heat exchange potential of Green Infrastructure* (2022)](https://doi.org/10.1016/j.geothermics.2022.102351) · [Associated dataset collection](https://doi.org/10.6084/m9.figshare.c.5312786)

## Try it locally

```bash
python -m pip install -r requirements.txt
jupyter lab notebooks/start-here.ipynb
```

The starter notebook runs without external data or checkpoints. For separate tools and earlier work, see the [temperature evaluator](validation/README.md) and [research archive](notebooks/archive/README.md).
