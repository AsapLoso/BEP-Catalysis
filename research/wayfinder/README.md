> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# Wayfinder plans

This folder holds project decision maps and their dispatch prompts. These documents track destinations, open work, and proposed deliverables; they are not implementation directories or scientific mind maps.

- [bep_v4_reactor_model.md](./bep_v4_reactor_model.md) is the current reactor planning map. Its V4 notebook deliverable is present as an imported snapshot at [notebooks/reference/v4/](../../notebooks/reference/v4/README.md). Presence is not completion: the snapshot has not been rerun in this checkout, its surface relaxation time and logarithm convention remain inherited assumptions, and the map's open questions stay open until an audited rate law is in place.
- [bep_v3_reactor_model.md](./bep_v3_reactor_model.md) is a short pointer retained for the prior V3 planning thread.
- [prompts/](./prompts/) contains the dispatch prompts associated with these plans.

Keep planning maps here. Personal scientific map changes follow the separate map-review procedure.

## Planning is not simulation

A completed checklist in this folder means a decision was made or a document was written. It never means a model was validated. The executable artefacts are the reference notebooks under [notebooks/reference/](../../notebooks/reference/README.md), and the author's own structure is the zero-kinetics [legacy skeleton](../../notebooks/reference/legacy/README.md).
