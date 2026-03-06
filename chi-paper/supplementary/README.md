# Full Project Inventory

This supplementary folder contains the machine-readable inventory referenced in the appendix of the FAccT draft.

Files:
- `full-project-inventory.csv`: complete list of all audited projects and products.
- `search-strings.txt`: targeted literature-mapping query templates.
- `coding-sheet-template.csv`: blank extraction sheet for the literature-mapping layer.
- `expert-questionnaire.md`: coding prompts for the public-evidence audit.
- `autonomy-review-template.md`: certificate template for pass / conditional pass / fail / unrated decisions.
- `autonomy-compass-codebook.md`: artifact/surface/deployment/evidence taxonomy, 0--5 anchors, confidence tags, domain-risk anchors, and worked examples.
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
- `level_or_surface`: revised `L0-L2` label for open-source rows or the frozen closed-source product surface tag
- `confidence`: scoring confidence for open-source rows
- `snapshot_date`: audit snapshot date

Note:
- The frozen CSV serializes only the most stable observable top-level tags (`application` / `framework` for open-source items and product surface types for closed-source items).
- The broader `A/S/D/E` taxonomy and levelability rules are defined in `autonomy-compass-codebook.md` and can be materialized in later frozen releases after object-type recoding is complete.
