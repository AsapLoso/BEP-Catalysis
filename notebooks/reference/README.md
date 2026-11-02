> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# Reactor notebook references

This folder contains implementations and proposals kept for comparison. The personal working notebook is [../unified_dynamic_reactor.ipynb](../unified_dynamic_reactor.ipynb). Edit that notebook by default; open a reference when a specific comparison is useful.

## Contents

- [legacy/](./legacy/README.md) contains the author's original first-principles Method-of-Lines skeleton and its `.py` copy. It assembles 1 480 coupled ODEs but every kinetic entry is `(0.0, 0.0)`, so it is a **structural skeleton with a transport-only null solution**, not a chemical model. Its defects are listed in its README.
- [v3/](./v3/) is the executed V3 vertical slice, including its vendor engine and locked environment. Its scope and limitations are documented in [research/specs/v3/README.md](../../research/specs/v3/README.md).
- [v4/](./v4/README.md) contains the imported V4 dynamic CO notebook, its builder, and an isolated copy of the engine used by that branch.
- [ai/](./ai/) contains an explicitly labeled AI proposal. Treat it as a comparison prompt, not scientific validation.
- [snapshots/](./snapshots/) contains saved drafts with incomplete provenance; they are retained for comparison.

Historical V1/V2 dynamic-response runs and literature benchmark work are indexed under [../benchmarks/](../benchmarks/README.md).

## Skeleton versus simulation

Two artefacts here can look alike in a notebook viewer and are not alike:

| Artefact | What it is | What it is not |
|---|---|---|
| [legacy/](./legacy/README.md) | The author's own MoL structure: axial convection, spherical pore diffusion, Langmuir–Hinshelwood bookkeeping, spatial visualizers, 1 480 state equations | Not a kinetic result. All eight kinetic entries are zero placeholders; the saved run is transport-only |
| [v3/](./v3/), [v4/](./v4/README.md) | Executed reference simulations with saved outputs from their source branches | Not owner-approved physics, and not rerun after import into this branch |

## Environment

These references target **Python 3.12 managed by Pixi** and **SciPy**. None of them requires Julia, SciML, or MATLAB.

## Reference discipline

Saved notebook outputs show what was present in those snapshots. They do not establish that the notebooks run in this repository, reproduce a paper, or validate the BEP model. Read each artifact's README and audit report before reusing equations or parameters.
