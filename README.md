# AI in preconstruction: quantity takeoff and early design

University of Chicago · CMSC 13000, AI for All · Autumn 2026  
Veronica Sokoloff Cortes, Felix Vogel, and Samih Sawiris

**Research question.** How closely do vendors’ claims about AI in preconstruction match researchers’ findings and contractors’ experience? The report examines two cases. The takeoff case compares Bobyard and Togal.AI claims with studies and contractor accounts. The design case examines Urbex, parcel data access, and Constructora Bolívar’s proposed workflow.

## Project materials

- [Read the report](final/report.pdf) or [edit the LaTeX source](final/report.tex) and [bibliography](final/references.bib). [Download the complete Overleaf project](final/preconstruction-overleaf.zip).
- [Download the editable summary slide](final/preconstruction-summary-slide.pptx).
- [See which claims have measured outcomes and what remains unknown](published-case/figures/claim-support.pdf). [Chart data and source keys](published-case/claim-support.csv)
- [Compare the speed claims and timing evidence](published-case/figures/claim-comparison.png). The [chart data](published-case/takeoff-time-evidence.csv) identify each source and what its clock covers.
- [Read the cleaned interview notes](interviews/README.md) for Orascom, Juan Carlos Gallego Patiño, and Urbex with Constructora Bolívar.
- [Reproduce the quantity comparison](published-case/README.md) using 29 published contractor and Togal quantities. [Sources and open questions](research-gaps.md)
- [Course report template](final/report-template.tex).

The report draws on published evidence, contractor interviews and the team’s reanalysis. The [classroom trial materials](benchmark/real-drawings/README.md) document an earlier proposal. Its run sheets are outside the report’s performance evidence.

## Reproduce the analysis

Run these commands from the repository root. The analysis and benchmark scorer use Python's standard library. Install the packages in [requirements.txt](requirements.txt) to regenerate the figures and synthetic sheets. Building the report PDF requires a LaTeX distribution with pdfLaTeX, BibTeX, and latexmk. The [official ICLR 2027 style](https://iclr.cc/Conferences/2027/AuthorGuidelines) is included for the course template.

~~~sh
python3 published-case/analyze.py
python3 benchmark/score.py benchmark/pilot/observations.csv
python3 -m pip install -r requirements.txt
python3 published-case/plot_figures.py
python3 published-case/plot_takeoff_time_evidence.py
python3 published-case/plot_claim_support.py
python3 final/build_report.py
~~~

The [benchmark instructions](benchmark/README.md) describe the synthetic drawing experiment and the saved first-pass pilot.

The college final-exam period runs December 8–11, 2026. The exact course slot, allotted presentation length, and submission details are in Canvas and remain unverified. [UChicago academic calendar](https://events.uchicago.edu/academic/calendar/year.php)

## Course milestones

The original proposal explored construction AI and how contractors might test takeoff tools on completed projects. [Proposal text](project-proposal.md) · [Original proposal](https://docs.google.com/document/d/1HLUziJJzwOXPAfs5ANQLGfyiyzp6gRDdBhTDLX7rv2g) · [Project check-in](project-check-in.md)

The mid-quarter report narrowed the study to **quantity takeoff**, the preconstruction task of counting and measuring elements from drawings. The team's comparison centered on **Bobyard and Togal.AI**. The professor's feedback called for comparing academic studies, vendor claims, and practitioner accounts using the same task and metric. Total takeoff time includes setup, checking, and corrections. The broader implications include labor cost, software cost, and whether a faster takeoff affects the project schedule. [Report text and working tab](mid-quarter-report.md) · [Revised Google Doc tab](https://docs.google.com/document/d/1bqa-yf1yvM1pfWrMDp3_nZuBSUWvgZju4VIRTbpaSts/edit?tab=t.5la8lwyodfml) · [Professor feedback notes](professor-feedback.md)

## Class requirements

| Milestone | Requirements in the recovered prompt |
| --- | --- |
| Proposal | One page, due October 19 at 11:59 p.m. Include team members, topic, background, questions, firsthand methods, and likely challenges. |
| Mid-quarter report | Two pages, due November 5 at 11:59 p.m. Report progress, findings, obstacles, and workarounds. |
| Final | A 4–5 page publication-style report, excluding references, and a presentation during the class final-exam slot. Include figures or tables of experimental results, conclusions, and future predictions. The prompt pairs a literature review with firsthand experimentation and allows interviews to augment the findings. A contribution list is optional. |

[Recovered course-project instructions](course-project-instructions.md) · [Original chat with the pasted prompt](https://chatgpt.com/c/6ac960a5-5fd8-83ea-ac7c-aca0e55f26d5)

The bundled [PDF from Downloads](mid-quarter-report-original.pdf) is four pages. The two-page figure above is the assignment's length requirement. The PDF by itself does not verify what was submitted.

## Evidence for the write-up

| Source | What it found or claimed | Scope |
| --- | --- | --- |
| Marulanda and colleagues, Simplar Journal | About 70% time savings with Togal.AI. Most adjusted classifications were within 5% of the On-Screen Takeoff comparison. | One first-time operator on selected architectural plans. The study tracked manual adjustments. [Original research and timing tables](https://simplarfoundation.org/wp-content/uploads/2025/12/Togal.AI-vs-On-Screen-Takeoff.pdf) |
| Togal.AI's account of the University of Kansas comparison | Up to 76% time savings across two fire station floor plans. In a mostly manual ceiling-plan control, the authors attributed the smaller difference to practice. | Vendor presentation of University of Kansas work. The headline and academic comparison draw on overlapping research and should be treated as related evidence. [Togal.AI case study](https://www.togal.ai/case-study/ku-study-togal-vs-ost) |
| Sadeh, Geloso, and Todorov, 2026 | 12 of 15 area measurements fell below the contractor's values. 11 of 13 count items matched exactly, with two door-count misses. | A single commercial project with 29 line items. The one length observation was excluded from the statistical comparison by unit. [Conference paper](https://storage.googleapis.com/cm-app-90d65.firebasestorage.app/ASC_2026_Papers/paper_157.pdf) |
| Bobyard product page and customer story | Bobyard claims a typical 50–90% reduction in takeoff time. Its Elite Landscaping story reports about 20–30 minutes versus four to six hours previously. | Vendor claim and vendor-published customer account. The team report does not provide a controlled Bobyard comparison. [Bobyard product page](https://www.bobyard.com/solutions/takeoffs) · [Customer story](https://www.bobyard.com/customer/how-elite-landscaping-boosted-win-rate-75-percent-with-bobyard/) |
| Orascom practitioner interview | Orascom described **about eight weeks as a best-case elapsed time** on a fully designed project with 500–1,000 drawings. The planned Bobyard milestone was **98% accuracy within 48 hours**. | Internal testing had yet to start on November 19. Orascom planned to compare quantities and cost against an executed project at common unit rates. The interview leaves the scoring formula and timing boundaries open. [Orascom interview notes](interviews/orascom-construction.md) |
| Abdelsalam, Ashmawi, and Nguyen, 2026 | Mean automated runtime of 42.3 seconds in five warm-start runs, versus 2.5–3.5 hours in three manual trials. Quantity validation exposed conduit-length discrepancies. | A BIM and language-model prototype for one electrical system. Sections 3.3 and 5.1–5.2 give raw figures that do not reconcile with the paper's stated percentage time saving and cost variance. Use the raw timings with their scope. [Buildings paper](https://www.mdpi.com/2075-5309/16/3/485) |
| Autodesk customer accounts | Windover reported more than 50% shorter quantity takeoff time with Forma Takeoff. IMC reported 40% shorter time with Assemble. | Customer stories published by Autodesk about distinct workflows. They offer context on digital takeoff and are separate from tests of Bobyard or Togal.AI. [Windover](https://construction.autodesk.com/resources/general-contractors-customer-stories/windover-construction-autodesk-takeoff) · [IMC](https://construction.autodesk.com/resources/customers/how-imc-construction-reduced-quantity-takeoff-time-by-40-percent/) |

The mid-quarter report reverses two RAG figures in one tab. Taiwo and colleagues report **5.2% for quality**, **9.4% for relevance**, and **4.8% for reproducibility** in construction-contract question answering. That study measured answer quality and did not time takeoffs. The original tabs and PDF are preserved as source snapshots. [Taiwo et al. preprint](https://arxiv.org/abs/2402.09939) · [Published paper](https://doi.org/10.1016/j.aej.2024.12.079)

Additional references cover BIM-based quantity takeoff, symbol detection in construction diagrams, and the digital takeoff baseline. [BIM takeoff](https://doi.org/10.1016/j.autcon.2023.105155) · [Symbol detection](https://doi.org/10.1007/s10032-024-00492-9) · [Autodesk takeoff presentation](https://www.autodesk.com/autodesk-university/class/Increase-Your-Estimating-Productivity-by-25-with-Autodesk-Takeoff-2023)

## What the interviews add

**Orascom Construction.** The interview gives the team direct evidence about how a contractor plans to evaluate Bobyard. The speaker estimated that surveying uses roughly 30% of pricing labor hours and described checking about 10% of a third-party takeoff, then another 10% if a large gap appears. Thurston Hall’s 5% cutoff describes the deviation on each line item. Orascom’s 10% describes the share of work initially checked. The two figures explain different parts of quality control. [Orascom interview notes](interviews/orascom-construction.md) · [Local comparison](published-case/README.md)

**Lot feasibility and early design.** Juan Carlos Gallego Patiño described a vendor that reportedly cut the time to assemble lot constraints from roughly 8–10 hours of manual work, or one to two days elapsed, to about 20 minutes. The vendor's identity remains unconfirmed. Turning those constraints into feasible building massing and unit-mix options, or *cabidas*, remained an open problem for his team. This is useful context for discussing the limits of automation in preconstruction. The timing describes lot-constraint research. [Lot feasibility interview notes](interviews/juan-carlos-gallego.md)

## What is still unverified

- The November 19 Orascom meeting is documented from the original notes and transcript excerpts supplied by Veronica. The lot-feasibility interview is documented from Veronica’s earlier notes.
- Orascom's Bobyard pilot results and the effect of adaptation to Egyptian drawing conventions remain unverified. The project's published and practitioner evidence supports conclusions about specific takeoff tasks, review needs, and adoption decisions.
- UChicago Canvas requires sign-in, so the current course announcement, exact final presentation time, and submission status could not be confirmed there. The connected Outlook mailbox also requires reauthentication.

Earlier drafting chats remain available in [Write AI Construction Section](https://chatgpt.com/c/6ad3a384-26dc-83e9-a065-ffea8af12019) and [Update report draft](https://chatgpt.com/c/6aeba6c9-c3e8-83e9-83bd-44acf29e7045).
