> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# Research files

This folder groups the evidence and planning behind the reactor notebooks. Use this index to tell source material, analysis, and planning apart.

## Source material

- [literature/](./literature/) contains papers, extracted text, and literature indexes. Verify scientific claims against the primary source files.
- [evidence/](./evidence/README.md) separates source transcriptions, analyses, and derived outputs from their original papers. Imported Schbib and Larsen audits retain their source-branch provenance and limitations.
- [reports/](./reports/README.md) indexes the consolidated benchmark audit reports.
- [specs/v3/](./specs/v3/) contains the V3 scope, source manifest, model blueprint, theory crosswalk, audit trail, and handoff drafts. The V3 implementation itself lives under [notebooks/reference/v3/](../notebooks/reference/v3/).
- [audits/](./audits/) contains focused model reviews and any calculations supporting those reviews.

## Project context and planning

- [notes/meetings/](./notes/meetings/) contains meeting records and project context.
- [wayfinder/](./wayfinder/) contains decision maps and their associated planning prompts. These are plans and open questions, not implemented model code or approval of scientific-map changes.
- [prompts/](./prompts/) contains cross-cutting prompts that do not belong to one Wayfinder map.

## What each layer is, and is not

Three different kinds of claim live under this folder, and the distinction decides what a reader may conclude.

| Layer | What it contains | What it cannot support |
|---|---|---|
| **Source material** (`literature/`, `evidence/`) | Transcriptions, extracts and provenance for primary papers | A claim that a transcription is complete, or that a paper's numbers are reproducible |
| **Analysis** (`reports/`, `audits/`) | Independent checks, reconciliations and stated gaps | A validated model. A blocked benchmark stays blocked until the gap is closed |
| **Planning** (`wayfinder/`, `prompts/`, `notes/`) | Destinations, open questions, meeting records | Any scientific result. A plan is not an implementation |

No document here is a simulation of the thesis case. The only executed model artefacts are the reference notebooks under [notebooks/reference/](../notebooks/reference/README.md), and the author's own structure is the zero-kinetics [legacy skeleton](../notebooks/reference/legacy/README.md).

Notebook locations and their roles are indexed in [../notebooks/README.md](../notebooks/README.md). Keep personal scientific mind maps separate from these planning maps and follow the map-review instructions before changing one.

## Environment

Analysis scripts and notebooks here target Python 3.12 with Pixi and SciPy. Nothing in this tree uses Julia, SciML, or MATLAB.
