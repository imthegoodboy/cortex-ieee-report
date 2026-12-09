# IEEE conference manuscript starter

[main.tex](main.tex) is a draft in IEEEtran conference format. The [section files](sections/) keep the prose independently editable, and [references.bib](references.bib) supplies numbered references through the IEEEtran bibliography style. The study includes an architecture figure, system equations, and an evaluation protocol.

With a TeX distribution containing IEEEtran, run from the repository root:

```bash
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

In Overleaf, import the repository files into one project, keep the folder layout, and set `paper/main.tex` as the main document. Follow the target venue's required template and review settings. [IEEE conference templates](https://cai.ieee.org/2025/manuscript-templates-for-conference-proceedings/) · [IEEEtran on CTAN](https://ctan.org/pkg/ieeetran)

Before submission, insert the actual author list and affiliations, identify the evaluated builds, and replace the results placeholder with measured outcomes. The [writing guide](../docs/12-writing-the-report.md) maps each paper section to the relevant study material.
