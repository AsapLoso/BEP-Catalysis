# BEP-Catalysis

Bachelor End Project research on acetylene semi-hydrogenation in a packed-bed reactor, with a proposed focus on carbon-monoxide-dependent selectivity and periodic operation.

## Start here: notebook and evidence status (31 October 2026)

This is a **research workspace**, not a validated, ready-to-run final thesis model. Source transcriptions, saved notebook outputs, proposed physics, and the author's own implementation must not be confused.

| Material | Where | Status |
| --- | --- | --- |
| **Author's working notebook** | [notebooks/unified_dynamic_reactor.ipynb](notebooks/unified_dynamic_reactor.ipynb) | Early four-cell conceptual sketch with pseudocode; **not a runnable reactor simulation**. This is the notebook the author intends to develop. |
| **V3 reference implementation** | [notebooks/reference/v3/](notebooks/reference/v3/) | Historical executed gas-phase transient/PSSA vertical slice with a pinned environment, numerical checks and important source-model limitations. **Reference, not independent thesis validation**. |
| **V4 reference** | [notebooks/reference/v4/](notebooks/reference/v4/) | Separate dynamic CO model snapshot; not promoted to the owner's implementation. |
| **Schbib (1996) benchmark** | [notebooks/benchmarks/](notebooks/benchmarks/README.md) and [audit](research/reports/schbib_parameter_and_benchmark_audit.md) | Reproduction remains unresolved for the reported species; do not cite it as validated PFR performance. |
| **Larsen (2024) benchmark** | [notebooks/benchmarks/](notebooks/benchmarks/README.md) and [audit](research/reports/larsen_2024_equation_and_baseline_audit.md) | Restricted benchmark audit, unresolved data conventions; **does not model CO**. |

**Immediate scientific gap:** there is currently no demonstrated, experimentally matched, fixed-temperature CO-sensitive PFR benchmark ready to serve as the thesis foundation. The [source-selection report](research/reports/isothermal_co_kinetics_source_selection.md) records an evidence-screened **NO SOURCE READY** result. Bos (1993) supplies a CO-sensitive rate-law candidate but its measurements use a Berty reactor; applying that law in a PFR is a model transfer, not reproduction of Bos's reactor.

## A short route for supervisor review

1. See the [23 October supervisor meeting directions](research/notes/meetings/2026-10-23_supervisor_meeting.md): reproducible steady-state literature benchmark first; only then dynamic/periodic CO operation.
2. Open the [notebook index](notebooks/README.md), then the author's early notebook and relevant reference notebooks **separately**. The V3 [model assumptions and receipts](research/specs/v3/README.md) are documented; they do not establish a finished thesis.
3. Review the [Schbib](research/reports/schbib_parameter_and_benchmark_audit.md) and [Larsen](research/reports/larsen_2024_equation_and_baseline_audit.md) audits before trusting parameter values or generated plots.
4. Agree on a **specific paper, one observable quantity and one reproducible operating point**, then implement and verify that minimal steady-state case in a clean notebook.

The [V3 Damian handoff](research/specs/v3/DAMIAN_HANDOFF.md) is a historical **draft for owner review**, not a sent communication or a statement of approval. No fresh model execution or scientific verification is claimed by this README update.

For deeper project navigation use the [research index](research/README.md) and [model structure notes](Structure.md). Agent/mapping workflows live under `.agents/` and are not prerequisite reading for reviewing a scientific notebook.


## Interactive Concept Map Viewer

To inspect the author's personal research hierarchy, claim citations, reader notes, and separate AI reference graphs:
1. Double-click [`Open_BEP_Mind_Map.bat`](./Open_BEP_Mind_Map.bat) (or run `python -m mindmap.preview --host 127.0.0.1 --port 8765 --owner-map "research/manual_map_sessions_2026_10_22/owner_working_map/current_map.yaml" --reference-map "research/manual_map_sessions_2026_10_22/owner_working_map/reference_map.yaml" --no-browser`).
2. Open your browser to `http://127.0.0.1:8765/?mode=owner`.
3. Click **Guided Tour** in the top navigation header for a 2-minute structured walkthrough across the main scientific branches. The tour card can be minimized/docked to the bottom via the `_` button or dragged across the screen.

## Optional branches and personal knowledge map

The [branch guide](research/SUPERVISOR_BRANCH_GUIDE.md) explains what is in this curated \`main\` workspace and links to the **separate personal knowledge tree and read-only local viewer**, optional AI reference maps, source-specific benchmark branches and historical archives. These branches are available for inspection, **not** merged wholesale or claimed as validated scientific progress. Start with the notebooks and limitations above; explore a separate branch only if a specific question requires it.
