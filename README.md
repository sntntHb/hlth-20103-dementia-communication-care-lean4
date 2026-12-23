# HLTH-20103: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20103: Maintaining Meaningful Communication in Dementia Care

[![Verify Lean 4](https://github.com/sntntHb/hlth-20103-dementia-communication-care-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20103-dementia-communication-care-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25485842.svg)](https://doi.org/10.5281/zenodo.25485842)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20103** (Wendy Moyle, *"Grand challenge of maintaining meaningful communication in dementia care"*, *Frontiers in Dementia*, 2023, `doi:10.3389/frdem.2023.1137897`).

## Main Formalized Theorems (`DementiaCommunicationCareResolution.lean`)
1. `communication_comprehension_signal_gain`: Exact supermodular comprehension gain $(a+\Delta a)(p_0+\Delta p) - a p_0 = a\Delta p + p_0\Delta a + \Delta a\Delta p > a\Delta p + p_0\Delta a$ when environmental facilitation and caregiver communication training are combined.
2. `agitation_medication_sparing_threshold`: Exact net-savings criterion $c_I < (r_0 - r_1) c_A$ for non-pharmacological communication interventions sparing antipsychotic adverse-event costs.
3. `staff_ratio_interaction_time_bound`: Exact per-resident interaction time gain $T/k_1 - T/k_2 = \frac{T(k_2 - k_1)}{k_1 k_2} > 0$ from improving resident-to-staff ratios.
4. `care_home_quality_of_life_aggregate`: `finSum` facility-wide resident-weighted quality-of-life dominance across dementia wards.
5. `dementia_communication_care_witness`: Concrete verified `RatQ` witness.

## Verification
```bash
lean -o DementiaCommunicationCareResolution.olean DementiaCommunicationCareResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25485842`](https://doi.org/10.5281/zenodo.25485842)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25485841`](https://doi.org/10.5281/zenodo.25485841)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
