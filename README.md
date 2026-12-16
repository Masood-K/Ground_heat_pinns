# Ground Heat PINNs

**Completed research project · M.Sc. Robotic Systems Engineering, RWTH Aachen University**

**Author:** Peerulla Masood Khan Patan

I developed a physics-informed neural network (PINN) in PyTorch to predict how temperature changes with time and depth in layered soil around a shallow ground heat exchanger. In the Newcastle field comparison reported in my research project thesis, the model achieved a **mean absolute temperature error of 0.73 °C**.

## Start here

Open [**the guided experiment**](notebooks/start-here.ipynb). One notebook now runs both 72-hour Case 6 examples: a constant or a daily sinusoidal surface temperature. It trains from scratch and plots temperature at four depths. No checkpoint or field dataset is needed.

```bash
python -m pip install -r requirements.txt
jupyter lab notebooks/start-here.ipynb
```

Set `CASE` to `"6-I"` or `"6-II"`, then run all cells. Use `"smoke"` for a two-update check, `"quick"` for a short demonstration, or `"original"` for the archived case's training budget and sample counts. The two original cases also use different boundary-loss weights; they are not a controlled comparison of the surface condition alone. None of these presets reproduces the Newcastle field-validation workflow.

To see a saved prediction plot without running anything, open [the original Case 6 I](notebooks/archive/case-06-i.ipynb) and scroll to **Soil temperature vs time at multiple depths**.

## What the model does

The network takes depth and time as inputs and predicts temperature. Training penalizes residuals of the transient heat equation and enforces the initial and boundary conditions through the loss. The thesis uses measured water content to prescribe moisture-dependent thermal properties. This is the **thermal component** of a proposed multiphysics model; it does not solve unsaturated flow jointly with heat transfer. Some public notebooks use prescribed time-varying diffusivity instead of field water-content inputs.

## Field validation reported in the thesis

The reference experiment used a layered-soil lysimeter for a ground heat exchanger integrated with sustainable drainage infrastructure in Newcastle upon Tyne, UK.

| Metric | Reported value |
| --- | ---: |
| Mean absolute error (MAE) | 0.7298 °C |
| Root mean squared error (RMSE) | 1.0730 °C |
| R² | 0.7364 |

The model followed the measured temperature trends at shallow and intermediate depths. The largest discrepancies were near the heater, including the peak response around 0.85 m depth. Values are from Section 3.2 of my October 2025 research project thesis, *Multi-Physics Informed Neural Networks in Urban Spaces*. The public notebooks do not reproduce the field metrics as checked in.

Field reference: [Yildiz & Stirling, *Ground heat exchange potential of Green Infrastructure* (2022)](https://doi.org/10.1016/j.geothermics.2022.102351). The paper links to the [associated dataset collection](https://doi.org/10.6084/m9.figshare.c.5312786); the data is not bundled here.

## Score paired predictions against measurements

The [validation guide](validation/README.md) shows how to calculate MAE, RMSE, and R² from a paired CSV and plot the residuals by depth. The included sample is **synthetic** so the evaluator can be run without sharing field data or model checkpoints. This checks an existing set of predictions; it does not recreate the thesis run.

## Research archive

[**Browse the archived notebook guide**](notebooks/archive/README.md) to see how the work progressed from initial heat-source examples to moisture-dependent and longer-duration simulations. All eight original notebooks, including their saved outputs, are preserved. For bookmarks that use the previous paths, see the [layout before streamlining](https://github.com/Masood-K/Ground_heat_pinns/tree/3b543e43364f47ce15a9667ce1cc58a99e972140).

## Robotics & AI context

This completed research project is separate from my ongoing M.Sc. thesis on an XPBD simulation solver. It demonstrates how I use scientific machine learning to model physical systems.

[Portfolio](https://masood-patan.vercel.app) · [GitHub profile](https://github.com/Masood-K)
