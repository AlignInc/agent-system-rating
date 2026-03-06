# IRR Workflow

This file defines how to produce the inter-rater reliability results that need to replace the current protocol-only wording in the paper.

## 1. What to sample

Use a blinded double-coded sample of `200` open-source items.

Recommended design:
- `30`-item calibration pilot with `3` coders to freeze the codebook
- `200`-item final IRR sample with `2` independent coders + `1` adjudicator
- Stratify the `200`-item sample by:
  - `artifact_group`
  - `authority_band`
  - `evidence_tier`

Suggested coding for strata:
- `artifact_group`: `application`, `framework`, or any stricter grouping you finalize
- `authority_band`: `0`, `1`, `2+`
- `evidence_tier`: `E0/E1`, `E2`, `E3`

## 2. What each coder should fill

Use:
- `supplementary/irr-doublecode-template.csv`

Required paired fields:
- `artifact_class_r1`, `artifact_class_r2`
- `deployment_proximity_r1`, `deployment_proximity_r2`
- `evidence_sufficiency_r1`, `evidence_sufficiency_r2`
- `capability_r1`, `capability_r2`
- `authority_r1`, `authority_r2`
- `watch_r1`, `watch_r2`
- `trace_r1`, `trace_r2`
- `spillover_r1`, `spillover_r2`
- `governance_r1`, `governance_r2`
- `nominal_level_r1`, `nominal_level_r2`
- `cert_status_r1`, `cert_status_r2`

Metadata fields:
- `item_id`
- `item_name`
- `corpus`
- `artifact_group`
- `authority_band`
- `evidence_tier`

Adjudication fields:
- `adjudicated_label`
- `adjudication_reason`
- `notes`

## 3. Allowed value formats

Use these exact code families.

Artifact class:
- `A1` to `A10`

Deployment proximity:
- `D0`, `D1`, `D2`, `D3`

Evidence sufficiency:
- `E0`, `E1`, `E2`, `E3`

Compass facets:
- integers `0` to `5`

Nominal level:
- `NA`, `L0`, `L1`, `L2`, `L3`, `L4`, `L5`

Certification status:
- `Pass`
- `Conditional pass`
- `Fail`
- `Unrated`

## 4. Where to put the files

Put the filled double-coded input here:
- `chi-paper/supplementary/irr-doublecode.csv`

Run the calculator:

```bash
cd "/Users/aaron/Library/Mobile Documents/com~apple~CloudDocs/aDropbox/HKUST/Paper Draft/Agent系統評級/chi-paper"
Rscript scripts/calc_irr.R supplementary/irr-doublecode.csv supplementary
```

The script writes:
- `chi-paper/supplementary/irr-results.csv`
- `chi-paper/supplementary/irr-confusions.csv`

## 5. What the script reports

Primary statistic:
- ordinal variables: `Gwet AC2 (quadratic)`
- nominal variables: `Gwet AC1`

Robustness statistic:
- ordinal variables: weighted Krippendorff alpha
- nominal variables: nominal alpha

Interpretability:
- weighted or unweighted percent agreement

## 6. What goes back into the paper

After `irr-results.csv` is generated, replace the IRR protocol-only wording in:
- `chi-paper/main.tex`

Specifically update:
- the reliability subsection in Methods
- the IRR table
- the limitation that currently says final coefficients are not yet reported
- the conclusion sentence that still says IRR must be added before submission

## 7. Minimum submission gate

Do not submit if any of these core variables are still weak after codebook freeze:
- `authority`
- `watch`
- `trace`
- `governance`
- `nominal_level`

Practical rule:
- if any of the above has `AC2 < 0.67`, tighten the codebook and recode before submission

## 8. Package requirement

The R script requires:
- `readr`
- `dplyr`
- `purrr`
- `tibble`
- `irrCAC`

If needed:

```r
install.packages(c("readr", "dplyr", "purrr", "tibble", "irrCAC"))
```
