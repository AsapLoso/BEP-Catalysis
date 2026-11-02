> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# Notebook benchmarks

This folder contains benchmark notebooks and saved benchmark snapshots. Keep each notebook beside a short note identifying its source, version, saved-output status, and whether it has actually been rerun in this checkout.

## Historical dynamic-response snapshots

| Folder | Notebook | Source snapshot |
|---|---|---|
| [v1/](./v1/) | `bep_dynamic_reactor_response.ipynb` | [Methanol-Catalysis commit `791e51c0eba11f4bd5095f48d0520c6af317f5f8`](https://github.com/AsapLoso/Methanol-Catalysis/blob/791e51c0eba11f4bd5095f48d0520c6af317f5f8/notebooks/bep_dynamic_reactor_response.ipynb) |
| [v2/](./v2/) | `bep_dynamic_reactor_response.ipynb` | [Methanol-Catalysis commit `2ee0dc1a84529d6830dcc628fc771878907fb22c`](https://github.com/AsapLoso/Methanol-Catalysis/blob/2ee0dc1a84529d6830dcc628fc771878907fb22c/notebooks/bep_dynamic_reactor_response.ipynb) |

These are historical literature-reproduction attempts. Their saved outputs were preserved from their source commits; they have not been freshly validated in this checkout. Their code uses the upstream `pbr` package. See [the V3 source manifest](../../research/specs/v3/SOURCE_MANIFEST.md) for pinned provenance and limitations.

## Literature benchmark work

| Study | Notebook and support | Audit record | Scope/status |
|---|---|---|---|
| Schbib (1996) | [steady-state audit](./schbib_1996_steady_state.ipynb), [historical snapshot](./schbib_1996_steady_state_historical.ipynb), [extent cross-check](./schbib_1996_extent_crosscheck.py) | [report](../../research/reports/schbib_parameter_and_benchmark_audit.md) | Table 6 reproduction for both reported species remains blocked; the report distinguishes source-faithful parameters from an author-shared but visually unverified correction. |
| Larsen (2024) | [historical benchmark](./larsen_2024_benchmark.ipynb), [source audit](./larsen_2024_source_audit.ipynb), [data](./data/) | [report](../../research/reports/larsen_2024_equation_and_baseline_audit.md) | Restricted selected-row audit, not a full refit; source conventions and several data discrepancies remain unresolved. It does not model CO. |

These are separate source studies and must not be combined into one parameter set or treated as a single validated reactor model. The notebooks retain their branch outputs; they have not been rerun after import to this branch.

The Schbib source files are archived in [research/literature/](../../research/literature/). The Larsen thesis PDF and page renders remain on its source branch because they are large binary artifacts: [Larsen branch snapshot](https://github.com/AsapLoso/BEP-Catalysis/tree/adf33269fadc2a70891a144ed6dd86f25c58db25/research/evidence/original).

The imported work came from [feat/schbib-co-benchmark](https://github.com/AsapLoso/BEP-Catalysis/tree/777eac20c6f4874a784c2831fa43fb3c18710ab7/notebooks/benchmarks) and [feat/larsen-pdag-benchmark](https://github.com/AsapLoso/BEP-Catalysis/tree/adf33269fadc2a70891a144ed6dd86f25c58db25/notebooks/benchmarks). Those feature branches remain available for continued work.

## Benchmark discrepancies, stated plainly

Neither benchmark is reproduced. The numbers below are the reason, not a rounding detail.

### Schbib (1996)

| Quantity | Value |
|---|---|
| Paper's measured C₂H₂ outlet (three cases) | 98.31 / 98.99 / 98.62 % |
| Printed parameter set, computed C₂H₂ outlet | 0.8409 / 0.0099 / 0.0018 % |
| Author-shared alternative set, worst C₂H₂ deviation | 1.475 percentage points (passes) |
| Author-shared alternative set, worst C₂H₄ deviation | 10.763 percentage points (fails) |

The printed set misses by roughly two orders of magnitude. The alternative set reproduces the C₂H₂ column but not C₂H₄, and its own provenance is visually unverified. Table 6 reproduction for both reported species is **blocked**, and Figures 1–4 remain gated.

One structural point matters for the CO hypothesis: the local rate ratio is `r_E / r_A = (k_E C_E) / (k_A C_A)`. Any CO factor appearing in both denominators cancels. Adding CO to that ratio therefore cannot, by itself, reproduce the reported selectivity — the CO dependence has to enter through a term that does not cancel.

### Larsen (2024)

The audit is a restricted selected-row comparison, not a refit. The following gaps block a full reproduction:

- The final-fit code is absent from the source.
- The `r_1,max` parameter is absent.
- The reactor normalisation is absent, so a computed rate cannot be put on the paper's basis.
- Eight parameters in Figure 6.6 are printed without units.
- Eq. 6.11 uses a first power where Appendix F uses a squared concentration dependence.
- The Pd3Ag table carries 77 rows against a stated `N = 41`.
- The study contains **no CO data at all**.

The PDF is an unpublished BSc thesis whose uploaded metadata shows a 2026-06-26 compilation date. Nothing in it can be used to constrain a CO-dependent rate law.

## A source that is explicitly rejected

**`bep_example_index.md` is not a valid source for this project and is repudiated here.** That file lives in the Aa Project Management article analyses, not in this repository, and it has been withdrawn as a reference. Its catalyst series is reversed relative to the primary literature, its Pd loadings are wrong, it invents process steps that no cited source describes, and its reactor geometry is fabricated. Do not take parameters, catalyst ordering, or operating conditions from it, and do not treat any number in it as a benchmark value.

## Environment

Python 3.12 with Pixi and SciPy. No benchmark notebook here uses Julia, SciML, or MATLAB, and no saved output was produced with them.
