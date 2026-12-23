# Cortex IEEE manuscript

The editable report uses the IEEEtran conference class. Open `main.tex` to set the title and author block. The byline is intentionally empty. The four section files contain the manuscript text. Numbered citations are generated from `references.bib`.

## Build

From the repository root, use the following commands with an IEEEtran-capable TeX installation.

```sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The source ZIP under `output/` places `main.tex`, `sections/`, and the three manuscript figures in an Overleaf-ready layout. Import the ZIP as a new project and compile `main.tex`.

## Supporting evidence

The source archive includes synthetic inputs, recorded outputs, and a numerical verifier. From the directory containing `evaluation/`, run the following command with Python to recompute the file totals, identifier counts, handoff sizes, and animation timings and check the permission decisions.

```sh
python evaluation/verify_results.py
```

The archive README gives the pinned Cortex revision, dependency versions, and commands for rerunning both probes. The eleven-task full-app protocol in `evaluation/tasks.md` is a proposed follow-up study.
