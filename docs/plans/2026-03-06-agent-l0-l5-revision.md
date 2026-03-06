# Agent L0-L5 Revision Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Revise the CHI draft so the L0-L5 framework is defined by responsibility transfer, while A2T becomes a secondary diagnostic layer for governance sufficiency.

**Architecture:** Rewrite the paper spine from top-down. First define the analytical framework using BST, CEDR, fallback ownership, A-ODD, and MBRC. Then reposition A2T, clustering, and the corpus as empirical population and governance-gap analysis rather than as generators of the levels. Finally align figures, ASAC, appendix wording, and conclusion to the same logic.

**Tech Stack:** LaTeX (`acmart`), BibTeX, local CSV-backed survey artifacts, `latexmk`.

---

### Task 1: Reframe the paper backbone

**Files:**
- Modify: `chi-paper/main.tex`

**Steps:**
1. Rewrite the abstract middle logic so levels are defined analytically by responsibility transfer.
2. Rewrite the introduction contribution list using the memo's five-part structure.
3. Add a backbone sentence in the introduction stating that autonomy level is responsibility transfer, not model capability or governance quality.

### Task 2: Rebuild the operational-mapping section

**Files:**
- Modify: `chi-paper/main.tex`

**Steps:**
1. Add CEDR and MBRC as primary constructs next to BST and A-ODD.
2. Rewrite the operational-mapping subsection so level assignment is primary and A2T is secondary.
3. Remove wording that lets clustering motivate or define the L0-L5 taxonomy.

### Task 3: Replace the level table logic

**Files:**
- Modify: `chi-paper/main.tex`

**Steps:**
1. Replace the existing L0-L5 table with columns for BST coverage, CEDR ownership, fallback ownership, A-ODD condition, and canonical interpretation.
2. Rewrite the surrounding subsection so L0-L2 are human-monitored regimes and L3-L5 are system-monitored regimes.
3. Add the memo's key boundary rules in prose, especially L2 vs L3 and L3 vs L4.

### Task 4: Reposition empirical analysis

**Files:**
- Modify: `chi-paper/main.tex`

**Steps:**
1. Rewrite the clustering subsection so it characterizes within-level or cross-level empirical profiles after level assignment.
2. Strengthen the claim that A2T diagnoses governance sufficiency within a level.
3. Clarify that the closed-product ladder is a packaging analysis and not the same thing as L-level assignment.

### Task 5: Rewrite figures and ASAC logic

**Files:**
- Modify: `chi-paper/main.tex`

**Steps:**
1. Replace Figure 1 caption/text with the two-stage autonomy assessment pipeline.
2. Replace Figure 2 caption/text with the intended validation workflow, carefully framed as a validation path rather than completed evidence.
3. Rewrite ASAC so nominal level assignment is separate from governance sufficiency and certification outcome.

### Task 6: Align discussion, conclusion, and appendix

**Files:**
- Modify: `chi-paper/main.tex`

**Steps:**
1. Tighten the discussion so it uses the revised backbone consistently.
2. Rewrite the L5 theoretical-endpoint section using the memo's sharper logic.
3. Check appendix tables and notes so no residual wording implies empirical L5 deployment or A-level/L-level conflation.

### Task 7: Verify and compile

**Files:**
- Modify if needed: `chi-paper/main.tex`

**Steps:**
1. Search the file for stale wording that conflicts with the new framework.
2. Run `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.
3. Fix any LaTeX or citation issues and re-run until the PDF is current.
