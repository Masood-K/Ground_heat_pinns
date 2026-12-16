# Ground Heat PINNs

**Completed research project · M.Sc. Robotic Systems Engineering, RWTH Aachen University**

**Author:** Peerulla Masood Khan Patan

I developed a physics-informed neural network (PINN) in PyTorch to predict how temperature changes with time and depth in layered soil around a shallow ground heat exchanger. In the Newcastle field comparison reported in my research project thesis, the model achieved a **mean absolute temperature error of 0.73 °C**.

## Start here

Open [Ground Heat Case 6 I](notebooks/case-06-i.ipynb) and scroll to **Soil temperature vs time at multiple depths** to see a saved prediction plot. This notebook runs a 72-hour example with stepped internal heating and a constant surface temperature. It trains from scratch and does not load a saved checkpoint. [Case 6 II](notebooks/case-06-ii.ipynb) adds a sinusoidal surface temperature.

These are example simulations, **not** the Newcastle field-validation workflow. The thesis also reports longer heating schedules; the 72-hour notebook is not an exact reproduction of those runs.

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

## Notebook index

The notebooks use consistent filenames; case numbers are unchanged. For references that use earlier filenames, see the [original notebook layout](https://github.com/Masood-K/Ground_heat_pinns/tree/f68cf84e6077936bf74b68ebae51231ad1cb6fd5).

- **Start here:** [Case 6 I](notebooks/case-06-i.ipynb) and [Case 6 II](notebooks/case-06-ii.ipynb) for stepped internal heating and a comparison of constant and sinusoidal surface conditions.
- **Other examples:** [Ground heat](notebooks/ground-heat.ipynb), [Case 5](notebooks/case-05.ipynb), [Case 5 II](notebooks/case-05-ii.ipynb), and [Sinusoidal heating](notebooks/sinusoidal-heating.ipynb).
- **Checkpoint-based experiments:** [Case 7](notebooks/case-07.ipynb) and [Case 8](notebooks/case-08.ipynb). These notebooks reference local checkpoints that are not bundled in the repository.

To explore the from-scratch example, open Case 6 I in Jupyter with Python, PyTorch, NumPy, and Matplotlib. The repository does not currently pin dependency versions.

## Robotics & AI context

This completed research project is separate from my ongoing M.Sc. thesis on an XPBD simulation solver. It demonstrates how I use scientific machine learning to model physical systems.

[Portfolio](https://masood-patan.vercel.app) · [GitHub profile](https://github.com/Masood-K)
