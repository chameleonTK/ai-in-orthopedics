# Practical AI for Orthopedic Surgeons

**Leveling Up as an AI-Powered Orthopedic Surgeon**

แนวทางการประยุกต์ใช้ปัญญาประดิษฐ์ (AI) สำหรับศัลยแพทย์ออร์โธปิดิกส์

**OD Orthopedic Thammasat University @ 2026-12-06**

Presented by **Pakawat Nakwijit, PhD**

This talk is for orthopedic surgeons and trainees. It starts with everyday tasks such as drafting and checking answers, then moves through literature review, workflow automation, software prototyping, and clinical AI development. Across these examples, the talk asks what clinicians need to verify and which decisions require human oversight.

[View the presentation PDF (104 slides)](main.pdf)

## Slide guide

| PDF pages | Section | What it covers |
| --- | --- | --- |
| 1–7 | Introduction | Choosing an AI approach based on the problem and the output you need |
| 8–13 | ASK | Using conversational AI for orthopedic tasks, structuring prompts, and verifying outputs |
| 14–19 | INTEGRATE | Working with AI features in familiar tools and reviewing AI-generated scientific figures |
| 20–41 | RESEARCH | Framing clinical questions with PICOTS, finding and comparing studies, and documenting AI assistance |
| 42–51 | AUTOMATE | Automating repeatable tasks, such as a research briefing, with explicit review and approval |
| 52–66 | PROTOTYPE | Using coding agents to test software ideas and evaluating prototypes such as medical calculators |
| 67–85 | DEVELOP | Defining a clinical decision, building and validating models, and exploring orthopedic imaging examples |
| 86–101 | RESPONSIBLE AI | Protecting patient privacy, checking evidence, and maintaining human oversight and accountability |
| 102–104 | Closing | Recap, key takeaways, and presenter contact details |

Responsible AI applies across all six levels. The seven companion research reports supply the evidence, and individual slides link to cited studies and official documents.

## Build the slides

The editable deck is [`main.tex`](main.tex), with figures, logos, and fonts in [`assets/`](assets/). Keep the source and assets together so XeLaTeX can find the bundled fonts and graphics.

From the repository root, run the following with `latexmk` and XeLaTeX installed.

```sh
cd slides
latexmk -xelatex -halt-on-error -interaction=nonstopmode -outdir=build/slides main.tex
```

The build writes `slides/build/slides/main.pdf`. For Overleaf, import the [source archive](presentation-overleaf.zip), replace its `main.tex` with the current file, and select XeLaTeX with `main.tex` as the main document.

Speaker notes are embedded in `\note{...}`. To generate a speaker copy, change `\setbeameroption{hide notes}` to `\setbeameroption{show notes}` in a separate copy of the source and compile it.