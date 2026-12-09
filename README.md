# AI-assisted quantity takeoff in construction

Felix Vogel, Veronica Sokoloff Cortes, and Samih Sawiris  
University of Chicago · CMSC 13000, AI for All · Autumn 2026

How much time can AI save when estimators count and measure items from 2D construction drawings, including the time spent checking and correcting the quantities? How does agreement with a reference differ for counts, lengths, and areas? This study examines Bobyard and Togal.AI during preconstruction.

[Read the research paper (PDF)](paper/report.pdf) · [Read the Markdown source](paper/report.md) · [Cite this study](CITATION.cff)

## What the study found

- At Thurston Hall, one of five ceiling finish quantities fell within 5% of the contractor’s reference, compared with four of five floor finishes and four of five exterior finishes. Togal.AI was lower on 12 of 15 area items. The only length item, base finish, was 79% below the reference. Uncorrected shortfalls can lower the affected bid lines at fixed unit prices. The area pattern is suggestive and comes from one building. [Data and analysis](published-case/README.md)
- One published fire-station comparison reported 37 minutes with Togal.AI, including manual adjustments, versus 155 minutes with On-Screen Takeoff. A separate classroom flooring study also reported a time saving through its check-and-sum step. [Timing data and sources](published-case/takeoff-time-evidence.csv)
- Bobyard customers reported faster takeoffs. The accounts reviewed leave correction time unclear. Orascom's interview describes a planned pilot and its acceptance target. [Practitioner evidence](interviews/README.md)

## Study materials

| Material | Contents |
| --- | --- |
| [Paper](paper/report.md) | Abstract, introduction, related work, methods, experimental setup, results, discussion, conclusion, and references |
| [Published-case analysis](published-case/README.md) | Original sources, transcribed quantities, time comparisons, scripts, and figures |
| [Practitioner interviews](interviews/README.md) | Takeoff review practices and related preconstruction workflows |
| [Archived classroom protocol](benchmark/real-drawings/README.md) | Four Library of Congress drawing packages, task cards, and blank logs from an earlier proposal |
| [Synthetic benchmark](benchmark/README.md) | Practice drawings, scoring code, and a completed first-pass vision-model pilot |
| [Research gaps](research-gaps.md) | Questions for professional trials and further source checks |
| [Course project records](final/README.md) | Course report on takeoff and parcel feasibility, LaTeX and Overleaf files, and an editable summary slide |

## Reproduce the paper

Run from the repository root with Python 3.10 or later.

```sh
python3 -m pip install -r requirements.txt
python3 published-case/analyze.py
python3 published-case/plot_figures.py
python3 published-case/plot_takeoff_time_evidence.py
python3 paper/build_report.py
```

To re-score the saved synthetic pilot, run `python3 benchmark/score.py benchmark/pilot/observations.csv`. The published-case calculations and pilot scorer use the Python standard library.

## Data and reuse

The [published-case documentation](published-case/README.md) identifies the sources for the extracted quantities and timings. The [real-drawing packet](benchmark/real-drawings/README.md#drawing-sources) gives survey citations and Library of Congress rights guidance. The AI products have separate terms of use. Team-authored code is available under MIT. The team's original material in the paper and specified benchmark files is available under CC BY 4.0. [License terms and file scope](LICENSE.md)
