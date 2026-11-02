> [!WARNING]
> **WORKING CANDIDATE — NOT OFFICIAL THESIS DOCUMENTATION**
> **Status:** Unmerged Working Draft / Candidate for Review Only.
> **Supervisory Notice:** This document is an unapproved working draft. It does not reflect an accepted TU Delft thesis submission, verified experimental claims, or merged main branch consensus. Do not cite, merge, or treat as official.

# Benchmark audit reports

These reports describe independent literature-source audits. Their conclusions apply to the stated candidate models and data subsets; they do not validate the personal reactor model.

- [Schbib parameter and benchmark audit](./schbib_parameter_and_benchmark_audit.md): the printed parameter set does not reproduce Table 6 acetylene conversion. The author-shared alternative remains visually unverified and does not reproduce both reported species. Full Table 6 and Figures 1–4 reproduction remain gated.
- [Larsen equation and baseline audit](./larsen_2024_equation_and_baseline_audit.md): a restricted selected-row comparison; the full all-experiment fit remains blocked by source-data, fit-mask, unit, and plot/table discrepancies. No CO effect is modeled.

Supporting notebooks are under [notebooks/benchmarks](../../notebooks/benchmarks/README.md). Source transcriptions and derived outputs are indexed in [research/evidence](../evidence/README.md).

## What a report here does and does not establish

A report establishes that a specific parameter set, applied to a specific equation set, produced a specific deviation from a specific printed table. That is the whole claim. It does not establish that the paper is wrong, that the model is right, or that any reactor behaves the way either predicts.

Both current benchmarks are **blocked**:

- **Schbib (1996).** The printed set gives 0.8409 / 0.0099 / 0.0018 % C₂H₂ against a reported 98.31 / 98.99 / 98.62 %. The author-shared alternative passes C₂H₂ within 1.475 percentage points but misses C₂H₄ by up to 10.763 points. Because `r_E / r_A = (k_E C_E) / (k_A C_A)`, a CO factor shared by both denominators cancels and cannot by itself produce the reported selectivity.
- **Larsen (2024).** Missing final-fit code, missing `r_1,max`, missing reactor normalisation, eight unitless Figure 6.6 parameters, an Eq. 6.11 first-power versus Appendix F squared conflict, a 77-row Pd3Ag table against a stated `N = 41`, and no CO data at all.

A report that ends in "blocked" is a finished audit. It is not a failure of the audit and not an invitation to substitute a plausible-looking parameter.

## A rejected source

`bep_example_index.md` lives in the Aa Project Management article analyses, not in this repository, and is **repudiated**. Its catalyst series is reversed, its Pd loadings are wrong, it invents process steps, and its reactor geometry is fabricated. No value in these reports is derived from it, and it must not be used as a benchmark input.

## Environment

Audit calculations run on Python 3.12 with Pixi and SciPy. No audit here uses Julia, SciML, or MATLAB.
