# Full Project Inventory

This supplementary folder contains the machine-readable inventory referenced in the appendix of the FAccT draft.

Files:
- `full-project-inventory.csv`: complete list of all audited projects and products.
- `search-strings.txt`: targeted literature-mapping query templates.
- `coding-sheet-template.csv`: blank extraction sheet for the literature-mapping layer.
- `irr-doublecode-template.csv`: blank two-coder template for the final IRR sample.
- `irr-instructions.md`: step-by-step instructions for producing final IRR coefficients.
- `expert-questionnaire.md`: coding prompts for the public-evidence audit.
- `autonomy-review-template.md`: certificate template for pass / conditional pass / fail / unrated decisions.
- `autonomy-compass-codebook.md`: artifact/surface/deployment/evidence taxonomy, 0--5 anchors, domain-risk anchors, and worked examples.
- `evidence-manifest.csv`: item-level evidence URLs and snapshot dates.

Coverage:
- `1,705` open-source GitHub projects
- `55` closed-source products
- `1,760` total entries

Columns in `full-project-inventory.csv`:
- `corpus`: `open_source` or `closed_source`
- `name`: repository full name or product name
- `url`: repository URL or product URL
- `provider_or_owner`: repository name or company/provider name
- `region_or_kind`: open-source project kind or closed-source region
- `category`: `repository` for open-source rows or product type for closed-source rows
- `level_or_surface`: `NL` for open-source framework rows, provisional `L0-L2` for open-source application rows, or the frozen closed-source product surface tag
- `confidence`: archival coarse evidence flag from the original release (`low` / `medium`); the paper's analytic uncertainty concept is evidence sufficiency rather than a separate confidence rubric
- `snapshot_date`: audit snapshot date

Note:
- The frozen CSV serializes only the most stable observable top-level tags (`application` / `framework` for open-source items and product surface types for closed-source items).
- In this frozen release, open-source frameworks are held in an `NL` bucket for nominal ladder purposes, while open-source applications retain provisional `L0-L2` readings.
- The broader `A/S/D/E` taxonomy and stricter levelability rules are defined in `autonomy-compass-codebook.md`.
