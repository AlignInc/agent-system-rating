# Main Figures Redesign

**Goal:** Rebuild the main paper around readable, publication-grade figures so the conceptual framework is legible to ordinary readers and reviewable by CHI audiences.

**Scope:** Replace the main-text tables for the ladder, compass, corpus overview, empirical profiles, commercial archetypes, and risk matrix with standalone vector figures. Keep appendix inventories as compact audit tables.

**Figure Set:**
- `Figure 1`: SAE-style `L0-L5` autonomy ladder matrix.
- `Figure 2`: `Autonomy Compass` six-card diagnostic panel.
- `Figure 3`: corpus overview dashboard for OSS and closed products.
- `Figure 4`: open-source empirical profile heatmap with share bars.
- `Figure 5`: commercial archetype cards.
- `Figure 6`: evidence-to-rating workflow.
- `Figure 7`: risk-bounded governance matrix.

**File Layout:**
- Figure source: `/Users/aaron/Library/Mobile Documents/com~apple~CloudDocs/aDropbox/HKUST/Paper Draft/Agent系統評級/chi-paper/figure_src/build_main_figures.py`
- Figure assets: `/Users/aaron/Library/Mobile Documents/com~apple~CloudDocs/aDropbox/HKUST/Paper Draft/Agent系統評級/chi-paper/figures/*.pdf`
- Main manuscript: `/Users/aaron/Library/Mobile Documents/com~apple~CloudDocs/aDropbox/HKUST/Paper Draft/Agent系統評級/chi-paper/main.tex`

**Design Rules:**
- Use publication-safe vector output with restrained color and strong contrast.
- Prefer matrix, dashboard, heatmap, and workflow layouts over dense tables.
- Keep one public language in the main paper: `Autonomy Ladder`, `Autonomy Compass`, and `Autonomy Review`.
- Treat clustering as ecology description only, never as the source of the ladder.

**Verification:**
- Rebuild all figure assets from source.
- Compile `main.tex` with `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
- Inspect rendered pages after compilation and fix layout collisions if they appear.
