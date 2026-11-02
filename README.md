> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# BEP-Catalysis

Bachelor End Project research on acetylene semi-hydrogenation in a packed-bed reactor, with a proposed focus on carbon-monoxide-dependent selectivity and periodic operation.

This is a **research workspace**, not a validated, ready-to-run final thesis model. Source transcriptions, saved notebook outputs, proposed physics, and the author's own implementation are different classes of material and must not be confused.

## Notebook and evidence status (2 November 2026)

| Material | Where | Status |
| --- | --- | --- |
| **Author's working notebook** | [notebooks/unified_dynamic_reactor.ipynb](notebooks/unified_dynamic_reactor.ipynb) | Early four-cell conceptual sketch with pseudocode. **Not a runnable reactor simulation.** This is the notebook the author intends to develop. |
| **Author's legacy Method-of-Lines skeleton** | [notebooks/reference/legacy/](notebooks/reference/legacy/README.md) | The author's own first-principles model: 1 480 coupled ODEs (`N_z = 20`, `N_r = 10`) coupling axial convection, spherical pore diffusion and Langmuir–Hinshelwood surface balances. Preserved as an **authentic structural skeleton** with spatial visualisers. All eight kinetic rate constants remain `(0.0, 0.0)` placeholders, so the saved run is a transport-only null solution. Known code and transport defects are listed in its README. |
| **V3 reference implementation** | [notebooks/reference/v3/](notebooks/reference/v3/) | Historical executed gas-phase transient/PSSA vertical slice with a pinned environment, numerical checks and important source-model limitations. **Reference, not independent thesis validation.** |
| **V4 reference** | [notebooks/reference/v4/](notebooks/reference/v4/) | Separate dynamic CO model snapshot; not promoted to the owner's implementation. |
| **Schbib (1996) benchmark** | [notebooks/benchmarks/](notebooks/benchmarks/README.md) and [audit](research/reports/schbib_parameter_and_benchmark_audit.md) | Reproduction remains unresolved for the reported species; do not cite it as validated PFR performance. |
| **Larsen (2024) benchmark** | [notebooks/benchmarks/](notebooks/benchmarks/README.md) and [audit](research/reports/larsen_2024_equation_and_baseline_audit.md) | Restricted benchmark audit, unresolved data conventions; **does not model CO**. |

## Simulation versus skeleton

Three different things are easy to confuse in this repository, and the distinction matters for any reader deciding what a plot proves.

- **A simulation** advances a closed equation set with kinetic parameters that actually convert the feed. Nothing here meets that bar for the thesis case yet.
- **A skeleton** is the structural model: state layout, discretisation, boundary handling and solver wiring. The [legacy Method-of-Lines model](notebooks/reference/legacy/README.md) is a skeleton. It integrates and produces plots, but with every rate constant left at zero it carries the inlet composition through the bed instead of reacting it.
- **A sketch** is the [author's four-cell notebook](notebooks/unified_dynamic_reactor.ipynb), which records intent and pseudocode without executable physics.

A skeleton that runs is not a validated model, and a sketch that names the right equations is not an implementation.

**Immediate scientific gap:** there is currently no demonstrated, experimentally matched, fixed-temperature CO-sensitive PFR benchmark ready to serve as the thesis foundation. The [source-selection report](research/reports/isothermal_co_kinetics_source_selection.md) records an evidence-screened **NO SOURCE READY** result. Bos (1993) supplies a CO-sensitive rate-law candidate but its measurements use a Berty reactor; applying that law in a PFR is a model transfer, not reproduction of Bos's reactor.

## Benchmark discrepancy transparency

Neither literature benchmark is resolved, and neither may be cited as a validated packed-bed result.

- **Schbib (1996)** — [audit](research/reports/schbib_parameter_and_benchmark_audit.md). The printed parameter set yields 0.8409 / 0.0099 / 0.0018 % C₂H₂ where the paper reports measured 98.31 / 98.99 / 98.62 %. An author-shared alternative set passes the C₂H₂ column within 1.475 percentage points but misses C₂H₄ by up to 10.763 points. Table 6 reproduction for both reported species is **blocked**. The CO denominator cancels from the local rate ratio `r_E / r_A = (k_E C_E) / (k_A C_A)`, so adding CO to that ratio cannot by itself reproduce the reported selectivity.
- **Larsen (2024)** — [audit](research/reports/larsen_2024_equation_and_baseline_audit.md). The audit is a restricted selected-row comparison, not a refit. The final-fit code, the `r_1,max` parameter and the reactor normalisation are **missing** from the source, eight Figure 6.6 parameters are printed without units, and the study contains no CO data at all.
- **`bep_example_index.md` is repudiated.** That file lives in the AaPM article analyses and is not a valid source for this project: its catalyst series is reversed, its Pd loadings are wrong, it invents process steps, and its reactor geometry is fabricated. Do not take parameters, catalyst ordering, or operating conditions from it.

## A short route for supervisor review

1. See the [23 October supervisor meeting directions](research/notes/meetings/2026-10-23_supervisor_meeting.md): reproducible steady-state literature benchmark first; only then dynamic/periodic CO operation.
2. Open the [notebook index](notebooks/README.md), then the author's early notebook, the legacy skeleton and the reference notebooks **separately**. The V3 [model assumptions and receipts](research/specs/v3/README.md) are documented; they do not establish a finished thesis.
3. Review the [Schbib](research/reports/schbib_parameter_and_benchmark_audit.md) and [Larsen](research/reports/larsen_2024_equation_and_baseline_audit.md) audits before trusting parameter values or generated plots.
4. Agree on a **specific paper, one observable quantity and one reproducible operating point**, then implement and verify that minimal steady-state case in a clean notebook.

The [V3 Damian handoff](research/specs/v3/DAMIAN_HANDOFF.md) is a historical **draft for owner review**, not a sent communication or a statement of approval. No fresh model execution or scientific verification is claimed by this README update.

For deeper project navigation use the [research index](research/README.md) and [model structure notes](Structure.md). Agent/mapping workflows live under `.agents/` and are not prerequisite reading for reviewing a scientific notebook.

## Runtime stack

Notebook work targets Python 3.12 with Pixi environments and SciPy. This repository does not use Julia, SciML, or MATLAB, and nothing in these documents should be read as proposing them.

## Interactive concept map viewer

To inspect the author's personal research hierarchy, claim citations, reader notes, and separate AI reference graphs:

1. Double-click [`Open_BEP_Mind_Map.bat`](./Open_BEP_Mind_Map.bat) (or run `python -m mindmap.preview --host 127.0.0.1 --port 8765 --owner-map "research/manual_map_sessions_2026_10_22/owner_working_map/current_map.yaml" --reference-map "research/manual_map_sessions_2026_10_22/owner_working_map/reference_map.yaml" --no-browser`).
2. Open your browser to `http://127.0.0.1:8765/?mode=owner`.
3. Click **Guided Tour** in the top navigation header for a two-minute structured walkthrough across the main scientific branches. The tour card can be minimised or docked to the bottom via the `_` button, and dragged across the screen.

## Optional branches and personal knowledge map

The [branch guide](research/SUPERVISOR_BRANCH_GUIDE.md) explains what is in this curated `main` workspace and links to the **separate personal knowledge tree and read-only local viewer**, optional AI reference maps, source-specific benchmark branches and historical archives. These branches are available for inspection, **not** merged wholesale or claimed as validated scientific progress. Start with the notebooks and limitations above; explore a separate branch only if a specific question requires it.
