# Engineering View Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Produce a submission-ready LaTeX manuscript and PDF for the invited *Engineering* `Views & Comments` article.

**Architecture:** Build a minimal Elsevier-style manuscript with short unnumbered sections, a compact bibliography, and no abstract or keywords. Keep all claims viewpoint-based and remove any unpublished empirical audit statements.

**Tech Stack:** LaTeX (`elsarticle`), BibTeX, `latexmk`, `pdftoppm`, `pdftotext`

---

### Task 1: Draft the article manuscript

**Files:**
- Create: `engineering_view.tex`
- Create: `engineering_view.bib`
- Reference: `Invitation Letter-Prof. Yike Guo.pdf`
- Reference: `chi-paper/references.bib`

**Step 1: Freeze the article frame**

Use the approved title, four-part structure, and pure-viewpoint framing.

**Step 2: Write the manuscript**

Include:
- direct opening claim
- autonomy ladder centered on responsibility transfer
- governability requirements for higher-autonomy systems
- engineering conclusion on safe human-AI symbiosis

**Step 3: Keep the bibliography compact**

Retain only references needed to support the viewpoint and keep the list below 15 items.

### Task 2: Compile and fix the PDF

**Files:**
- Modify: `engineering_view.tex`
- Build artifact: `engineering_view.pdf`

**Step 1: Run the build**

Run: `latexmk -pdf engineering_view.tex`

**Step 2: Resolve compile issues**

Fix LaTeX warnings or errors that would affect readability, references, or page layout.

**Step 3: Rebuild**

Run the same build again until the PDF is generated cleanly enough for review.

### Task 3: Verify article constraints and layout

**Files:**
- Verify: `engineering_view.tex`
- Verify: `engineering_view.pdf`

**Step 1: Check length**

Run a word-count command on the manuscript text and keep it under 2000 words.

**Step 2: Check rendering**

Render the PDF pages to images and inspect for clipped text, bad spacing, or broken references.

**Step 3: Check invitation compliance**

Confirm:
- no abstract
- no keywords
- short subtitles only
- no figures or tables
- references under 15
