# Ground Heat PINNs

![Ground Heat PINNs. Schematic of the 456-hour simulation showing the soil layer interface at 0.15 m and the heater at 0.85 m.](assets/ground-heat-overview.svg)

**Peerulla Masood Khan Patan** · RWTH Aachen University · October 2025

I built a PyTorch model that predicts soil temperature from depth and time using the heat equation and initial and boundary conditions. I used it to study how a shallow ground heat exchanger warms different soil layers.

**[Explore the six thesis figures](notebooks/thesis/README.md)** · **[Open the quick demo](notebooks/start-here.ipynb)** · **[Read the field validation](#field-validation-reported-in-the-thesis)**

## Heating layered soil over 456 hours

![Simulated soil temperatures at four depths over 456 hours. The largest temperature rise occurs at 0.85 m, near the heater.](notebooks/thesis/figures/figure-3-4-temperature-over-time.png)

*Figure 3.4 · Set I, Case 2. Orange bands mark the 50 W, 30 W and 10 W heating periods. The curves are simulated temperatures, not field measurements.*

The strongest warming is at **0.85 m**, near the heater. Closer to the surface, the daily temperature cycle is more visible. [See the final temperature-by-depth plot and the notebook for this case.](notebooks/thesis/README.md#set-i-case-2)

## Field validation reported in the thesis

The model had a **mean absolute temperature error of 0.73 °C** against measurements from an instrumented soil column in Newcastle. The largest discrepancies were near the heater, including the peak response around 0.85 m depth.

**MAE:** 0.7298 °C · **RMSE:** 1.0730 °C · **R²:** 0.7364

Source: Section 3.2 of my research project thesis, *Multi-Physics Informed Neural Networks in Urban Spaces*. The public notebooks and synthetic evaluation example do not reproduce the field run.

Field reference: [Yildiz & Stirling, *Ground heat exchange potential of Green Infrastructure* (2022)](https://doi.org/10.1016/j.geothermics.2022.102351) · [Associated dataset collection](https://doi.org/10.6084/m9.figshare.c.5312786)

## Explore the code

- [Thesis notebooks and figures](notebooks/thesis/README.md): three experiments, with a direct link from each plot to its notebook.
- [Quick demo](notebooks/start-here.ipynb): run a 72-hour example without external data or saved weights.
- [Temperature evaluator](validation/README.md): compare paired temperatures with the included synthetic example or your own data.
- [Earlier research notebooks](notebooks/archive/README.md): eight historical notebooks and their saved outputs.

<details>
<summary>Setup and model scope</summary>

```bash
python -m pip install -r requirements.txt
jupyter lab notebooks/start-here.ipynb
```

Leave `PRESET = "quick"` for the starter demo. Use `"smoke"` for a two-update check or `"original"` for the archived case's training settings.

The thesis uses measured water content to prescribe moisture-dependent thermal properties. This is the thermal component of a proposed multiphysics model; it does not solve unsaturated flow jointly with heat transfer. Some public notebooks use prescribed time-varying diffusivity instead. The thesis and its field data are not bundled here. This research project is separate from my XPBD master's thesis.

</details>

[Portfolio](https://masood-patan.vercel.app) · [GitHub profile](https://github.com/Masood-K)
