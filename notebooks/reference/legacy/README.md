> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# Legacy Method-of-Lines skeleton (author's original model)

This folder preserves the author's own first-principles reactor model, written before the literature kinetic benchmarks were examined. It is kept because the structure is genuine author work and the discretisation, state layout and visualisers are reusable. It is **not** a chemical result.

Two files, same content:

- [`c2h2_hydrogenation_transient_model.py`](./c2h2_hydrogenation_transient_model.py) — the runnable script.
- [`c2h2_hydrogenation_transient_model.ipynb`](./c2h2_hydrogenation_transient_model.ipynb) — the notebook form, with the saved run output and the spatial visualiser panels.

## What the skeleton actually assembles

| Item | Value |
|---|---|
| Axial nodes `N_z` | 20 |
| Radial nodes `N_r` | 10 |
| Gas-phase species `N_gas` | 4 |
| Surface species `N_surf` | 3 |
| State equations | 1 480 |
| Kinetic entries | 8, every one set to `(0.0, 0.0)` |
| Integrator | `scipy.integrate.solve_ivp`, BDF |
| Saved wall-clock cost | 324.70 s for 10 s of physical time |

The 1 480 count follows directly from the discretisation: `20×4` gas nodes at the pellet surface, `20×10×4` intraparticle gas nodes, and `20×10×3` intraparticle surface nodes, i.e. `80 + 800 + 600`.

The model couples axial convection in the bed with spherical pore diffusion inside each pellet and Langmuir–Hinshelwood surface balances on the pore wall. The saved run includes three `plt.subplots(1, 3)` visualiser panels showing the axial and radial concentration structure.

## Skeleton, not simulation

Every entry in the kinetic table is the placeholder pair `(0.0, 0.0)`. With all rate constants zero the right-hand side reduces to transport only: the inlet composition is carried through the bed and diffuses into the pellets without reacting. The saved output is therefore a **transport-only null solution**. It demonstrates that the state assembly, boundary wiring and solver call work. It says nothing about conversion, selectivity, or any acetylene chemistry.

Do not read a plot from this notebook as evidence about catalyst behaviour.

## Known code and transport defects

These are recorded so the skeleton is not mistaken for a correct implementation. They were found by reading the source, not by a passing test suite.

- **Pellet surface is overwritten inside the RHS.** The pseudo-homogeneous Dirichlet surface condition assigns `c_p[z, -1, :]` on every right-hand-side evaluation. That overwrites the surface value the pore-diffusion operator just produced, so the boundary is imposed rather than coupled.
- **Radial spacing does not match the node count.** The radial step is built from `N_r` while the loop indexes `N_r` interior nodes, leaving the spacing inconsistent with the actual node positions.
- **Particle-volume integral is missing the `4π` factor.** The shell integral uses `r**s * dr` without the `4π` that the spherical volume element requires, so particle-scale quantities are off by a constant factor.
- **Cost is disproportionate.** 324.70 s of wall clock for 10 s of physical time on a zero-kinetics problem indicates the state layout and Jacobian structure are not yet efficient.

None of these defects change the null result, because the null result comes from the zero kinetics. They matter for anyone reusing this structure.

## Status and intended use

Treat this as the author's structural starting point: a correct-looking scaffold that needs its boundary coupling, radial discretisation and volume weighting repaired before kinetics are inserted. When a benchmark is chosen, the repaired structure and the literature rate law should be implemented and verified in the personal working notebook ([../../unified_dynamic_reactor.ipynb](../../unified_dynamic_reactor.ipynb)), not retrofitted here.

Runtime target is **Python 3.12 with SciPy**, consistent with the rest of the repository. No part of this model uses Julia, SciML, or MATLAB.
