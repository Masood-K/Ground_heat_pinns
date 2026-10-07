# Ground Heat PINNs

**Completed research project — M.Sc. Robotic Systems Engineering, RWTH Aachen University**

**Author:** Peerulla Masood Khan Patan

Physics-Informed Neural Networks (PINNs) for one-dimensional transient heat conduction in layered soil, with validation against experimental field data.

## Research scope

The study examines heat transfer in Ground Source Heat Exchangers (GSHEs) integrated with Sustainable Drainage Systems (SuDS). The model incorporates moisture-dependent thermal properties and layered soil with piecewise material properties. Predictions were validated against experimental field data from Newcastle upon Tyne, UK.

This completed research project is separate from my ongoing M.Sc. thesis on an XPBD simulation solver.

## Main components

- A PINN formulation for transient 1D heat conduction with internal heating.
- Moisture-dependent thermal properties, including diffusivity and heat capacity.
- Layered soil modeling with piecewise material properties.
- Validation against experimental field observations.
- Implementation using Python, PyTorch and Jupyter notebooks.

## Notebook index

- [Ground_heat.ipynb](Ground_heat.ipynb)
- [Ground_heat-Case5.ipynb](Ground_heat-Case5.ipynb)
- [Ground_heat-Case5-II.ipynb](Ground_heat-Case5-II.ipynb)
- [Ground_heat_case_6_I.ipynb](Ground_heat_case_6_I.ipynb)
- [Ground_heat_case_6_II.ipynb](Ground_heat_case_6_II.ipynb)
- [Ground_heat_case_7.ipynb](Ground_heat_case_7.ipynb)
- [Ground_heat_case_8.ipynb](Ground_heat_case_8.ipynb)
- [Ground_heat_sine.ipynb](Ground_heat_sine.ipynb)

## Reproducing an experiment

Open the selected notebook in Jupyter. Review its imports, physical parameters, initial and boundary conditions, input-file paths and training settings before running it.

This repository's file listing contains notebooks and this README; the experimental field dataset is not included as a separate data file. Check the selected notebook for data requirements and supply any external inputs it references. A shared, version-pinned environment and a single reproducibility command are not currently documented.

## Robotics & AI context

This work supports my interests in PDE modeling, Scientific ML and physics-based simulation within a broader robotics direction.

[Portfolio](https://masood-patan.vercel.app) · [GitHub profile](https://github.com/Masood-K)
