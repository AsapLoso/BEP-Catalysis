> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# Notebook workspace

This folder separates the notebook you are actively developing from archived implementations and benchmark work. Read the three categories below as different kinds of artefact: a **sketch**, a **skeleton**, and a **reference simulation**.

## Personal work

- [unified_dynamic_reactor.ipynb](./unified_dynamic_reactor.ipynb) is the personal working notebook and the default notebook to edit. It is an **early four-cell conceptual sketch** containing pseudocode and prose. It does not assemble a solver, does not advance a state vector, and produces no simulation output. Its four cells are the intended structure for later work, not a reactor model.

## Reference implementations

- [reference/](./reference/README.md) indexes the preserved implementations and proposals.
- [reference/legacy/](./reference/legacy/README.md) contains the author's **original first-principles Method-of-Lines skeleton** ([`c2h2_hydrogenation_transient_model.ipynb`](./reference/legacy/c2h2_hydrogenation_transient_model.ipynb) and its `.py` copy). It is the implementation most individually tailored by the author before encountering literature kinetic benchmarks. It assembles the full multi-scale state space of 1 480 coupled ODEs ($N_z = 20$, $N_r = 10$, $N_{gas} = 4$, $N_{surf} = 3$) coupling axial convection, spherical pore diffusion, and Langmuir–Hinshelwood structure, and it ships spatial visualizers. **Its kinetic table is a placeholder:** all eight entries are `(0.0, 0.0)`, so the saved run is a transport-only null solution rather than a chemical result. Its known code and transport defects are listed in its own README.
- [reference/v3/](./reference/v3/) contains the V3 vertical slice and its pinned environment. It is a separate executed implementation for study, not the personal working notebook.
- [reference/v4/](./reference/v4/README.md) contains the V4 dynamic CO model snapshot and its isolated engine copy. It is a reference implementation, not the personal working notebook.
- [reference/ai/](./reference/ai/) and [reference/snapshots/](./reference/snapshots/) hold AI proposals and saved drafts, with provenance described in the reference index.

## Benchmarks

- [benchmarks/](./benchmarks/README.md) indexes the historical V1/V2 snapshots and the imported Schbib (1996) and Larsen (2024) benchmark work.
- Audit reports, source transcriptions, and derived tables are indexed under [research/evidence/](../research/evidence/README.md) and [research/reports/](../research/reports/README.md).

See [research/](../research/README.md) for literature, model specifications, audit records, meeting notes, prompts, and planning maps.

## Environment

Everything under this folder targets **Python 3.12 managed by Pixi**, with **SciPy** for integration and linear algebra. No notebook here depends on Julia, SciML, or MATLAB, and no saved output was produced with them.

## Owner-led science workflow

[`bep-guided-science-loop`](../.agents/skills/bep-guided-science-loop/SKILL.md)
governs discussion, *incremental approved map updates*, and eventual
implementation in this personal notebook. Reference output and passing
tests are not proof of experimental validity or owner understanding.
The owner map may be on another approved branch: verify before editing.
[Backend requirements](../research/workflows/bep_conversational_map_backend.md)
are specified, **not yet tested as a live editor**.
