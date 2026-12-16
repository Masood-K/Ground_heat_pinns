# Ground Heat PINNs

**Predicting how heat moves through layered soil with physics-informed machine learning**

Peerulla Masood Khan Patan · Research project, RWTH Aachen University

I built a PyTorch model that predicts soil temperature from depth and time. The model learns from the heat equation and from initial and boundary conditions. I used it to study how a shallow ground heat exchanger warms different soil layers.

**Thesis result:** The model had a **mean absolute temperature error of 0.73 °C** against measurements from a Newcastle field experiment. [See the validation details below](#field-validation-reported-in-the-thesis).

[View the six thesis plots](notebooks/thesis/README.md) · [Run the quick demo](notebooks/start-here.ipynb) · [Read the field validation](#field-validation-reported-in-the-thesis)

## A 456-hour heating experiment

![Thesis Figure 3.4: predicted soil temperature at four depths during a 456-hour heating experiment.](notebooks/thesis/figures/figure-3-4-temperature-over-time.png)

*Thesis Figure 3.4. The orange shading marks three heating periods (50 W, 30 W and 10 W). The lines are model predictions at four depths. [See the matching depth profile and notebook](notebooks/thesis/README.md#set-i-case-2).*

## Where to start

| If you want to… | Open this |
| --- | --- |
| See how the model works and run it | [Run the soil-temperature demo](notebooks/start-here.ipynb). Choose a constant or daily-varying surface temperature. No data file or saved weights are needed. |
| Check predictions against measurements | [Compare temperatures](validation/README.md). Run the evaluator on its synthetic example or supply your own paired results. |
| Explore the thesis experiments | [See the 456-hour and 72-hour simulations](notebooks/thesis/README.md), with three notebooks and six matching thesis plots. |
| Browse the earlier development experiments | [Read the experiment guide](notebooks/archive/README.md). It explains what each case was for, so you don't have to guess from the filenames. |

<details>
<summary><strong>Run the demo on your computer</strong></summary>

```bash
python -m pip install -r requirements.txt
jupyter lab notebooks/start-here.ipynb
```

Leave `PRESET = "quick"` for a short demonstration. Use `"smoke"` for a two-update check or `"original"` for the archived case's training settings. The two cases have different boundary-loss weights and training budgets, so they are not a controlled comparison of only the surface condition.

</details>

## Field validation reported in the thesis

The Newcastle reference experiment used an instrumented layered-soil column. The model followed the temperature trends at shallow and intermediate depths; the largest discrepancies were near the heater, including the peak response around 0.85 m depth.

| Metric | Thesis result |
| --- | ---: |
| Mean absolute error (MAE) | 0.7298 °C |
| Root mean squared error (RMSE) | 1.0730 °C |
| R² | 0.7364 |

Source: Section 3.2 of my October 2025 research project thesis, *Multi-Physics Informed Neural Networks in Urban Spaces*. The public demo and synthetic evaluation example do not reproduce these metrics.

Field reference: [Yildiz & Stirling, *Ground heat exchange potential of Green Infrastructure* (2022)](https://doi.org/10.1016/j.geothermics.2022.102351) and [associated dataset collection](https://doi.org/10.6084/m9.figshare.c.5312786). The data is not bundled here.

<details>
<summary><strong>Model scope and research archive</strong></summary>

The thesis uses measured water content to prescribe moisture-dependent thermal properties. This is the thermal component of a proposed multiphysics model; it does not solve unsaturated flow jointly with heat transfer. Some public notebooks use prescribed time-varying diffusivity instead of field water-content inputs.

The eight original notebooks and their saved outputs remain in the [research archive](notebooks/archive/README.md). For older notebook links, see the [layout before streamlining](https://github.com/Masood-K/Ground_heat_pinns/tree/3b543e43364f47ce15a9667ce1cc58a99e972140). This research project is separate from my XPBD master's thesis.

</details>

[Portfolio](https://masood-patan.vercel.app) · [GitHub profile](https://github.com/Masood-K)
