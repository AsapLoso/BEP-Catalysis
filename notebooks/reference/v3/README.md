> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# V3 reference implementation

This directory contains the V3 vertical slice, its vendored engine, and its locked Python environment. It is preserved as a separate implementation for study and comparison; the personal working notebook remains [../../unified_dynamic_reactor.ipynb](../../unified_dynamic_reactor.ipynb).

Use the V3 research index for its purpose, source provenance, reproduction command, saved-run status, and scientific limitations: [research/specs/v3/README.md](../../../research/specs/v3/README.md).

## Simulation, not skeleton

Unlike [../legacy/](../legacy/README.md), the V3 slice is an **executed reference simulation**: it carries non-zero kinetics, has saved outputs, and was run inside a pinned environment recorded in its source manifest. That makes it a real numerical result for the gas-phase transient/PSSA case it implements.

It is still not thesis validation. The physics choices belong to that snapshot, the engine is vendored rather than shared with the other references, and its saved outputs were not rerun after import into the central branch. Review the manifest before quoting any number from it.

## Runtime

Python 3.12 with SciPy, pinned through Pixi. The V3 slice does not use Julia, SciML, or MATLAB, and no saved output was produced with them.
