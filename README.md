# AI for All construction project

UChicago CMSC 13000, Autumn 2026. Team 12 was Veronica Sokoloff Cortes, Felix Vogel, and Samih Sawiris. The check-in listed the project as “AI in Construction/Data Centers.” The mid-quarter report was titled “AI and cost savings in construction.” [UChicago course listing](https://course-info.cs.uchicago.edu/static/cmsc-courses-descriptions.html) · [Project check-in](project-check-in.md)

## Report and presentation

- [Read the existing report draft](final/report.pdf) or [open its source](final/report.md). The draft compares academic research, vendor materials, and practitioner interviews. Five body pages precede the references.
- [Open the supplied final-report template](final/report-template.tex). The blank LaTeX template requires the course's ICLR style, math commands, and bibliography files.
- [Review the research gaps](research-gaps.md) before drafting in the new template.
- [Reproduce the local comparison](published-case/README.md). The Excel workbook, CSV, and plotting scripts compare 29 published Togal.AI quantities with the contractor’s values for Thurston Hall.
- [Open the editable presentation](https://chatgpt.com/space/page_9b9df986224481918b3a1d030dc61293) or [read the eight-slide PDF snapshot](presentation/ai-in-construction-and-data-centers.pdf). The two Thurston Hall charts are on slides 4 and 5. The viewer offers a PowerPoint export.
- [Orascom follow-up draft](final/orascom-follow-up-draft.md). The draft asks for the pilot outcome, metric definitions, and permission to cite.

The project uses published and interview evidence about Bobyard and Togal.AI. The local comparison recalculates published quantities, using a contractor's takeoff as the reference.

## Reproduce the analysis

Run these commands from the repository root. The analysis and benchmark scorer use Python's standard library. Install the packages in [requirements.txt](requirements.txt) to regenerate the figures, synthetic sheets, and existing report PDF.

~~~sh
python3 published-case/analyze.py
python3 benchmark/score.py benchmark/pilot/observations.csv
python3 -m pip install -r requirements.txt
python3 published-case/plot_figures.py
python3 final/build_report.py
~~~

The [benchmark instructions](benchmark/README.md) describe the synthetic drawing experiment and the saved first-pass pilot.

The college final-exam period runs December 8–11, 2026. The exact course slot, allotted presentation length, and submission details are in Canvas and remain unverified. [UChicago academic calendar](https://events.uchicago.edu/academic/calendar/year.php)

## Where the project landed

The proposal asked broadly whether AI could reduce construction costs and speed up projects, with data centers as a possible application. It proposed studying how Orascom and Weitz evaluate tools, including whether Bobyard outputs on completed work could be checked against known quantities and adapted to Egyptian standards. These were proposed methods. [Proposal text](project-proposal.md) · [Original proposal](https://docs.google.com/document/d/1HLUziJJzwOXPAfs5ANQLGfyiyzp6gRDdBhTDLX7rv2g)

The mid-quarter report narrowed the study to **quantity takeoff**, the preconstruction task of counting and measuring elements from drawings. The team's comparison centered on **Bobyard and Togal.AI**. The professor's feedback called for comparing academic studies, vendor claims, and practitioner accounts using the same task and metric. Total takeoff time includes setup, checking, and corrections. The broader implications include labor cost, software cost, and whether a faster takeoff affects the project schedule. [Report text and working tab](mid-quarter-report.md) · [Revised Google Doc tab](https://docs.google.com/document/d/1bqa-yf1yvM1pfWrMDp3_nZuBSUWvgZju4VIRTbpaSts/edit?tab=t.5la8lwyodfml) · [Professor feedback notes](professor-feedback.md)

A concise version of the research question is **how much time can AI-assisted quantity takeoff save on the same drawings after a human checks and corrects the output, and how does accuracy vary between counts, lengths, and areas?**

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
| Victoria and Brian, Construction Research Congress 2026 | About 70% time savings with Togal.AI. Reported quantities were within 5% of the On-Screen Takeoff comparison. | One first-time operator on selected architectural plans. The study tracked manual adjustments. [ASCE paper](https://doi.org/10.1061/9780784486986.086) |
| Togal.AI's account of the University of Kansas comparison | Up to 76% time savings on the fire station case and approximately 22% on the more complex reflected ceiling plan. | Vendor presentation of University of Kansas work. The headline and academic comparison draw on overlapping research and should be treated as related evidence. [Togal.AI case study](https://www.togal.ai/case-study/ku-study-togal-vs-ost) |
| Sadeh, Geloso, and Todorov, 2026 | 12 of 15 area measurements fell below the contractor's values. 11 of 13 count items matched exactly, with two door-count misses. | A single commercial project with 29 line items. The one length observation was excluded from the statistical comparison by unit. [Conference paper](https://storage.googleapis.com/cm-app-90d65.firebasestorage.app/ASC_2026_Papers/paper_157.pdf) |
| Bobyard product page and customer story | Bobyard claims a typical 50–90% reduction in takeoff time. Its Elite Landscaping story reports about 20–30 minutes versus four to six hours previously. | Vendor claim and vendor-published customer account. The team report does not provide a controlled Bobyard comparison. [Bobyard product page](https://www.bobyard.com/solutions/takeoffs) · [Customer story](https://www.bobyard.com/customer/how-elite-landscaping-boosted-win-rate-75-percent-with-bobyard/) |
| Orascom practitioner interview | Orascom described **about eight weeks as a best-case elapsed time** on a fully designed project with 500–1,000 drawings. The planned Bobyard milestone was **98% accuracy within 48 hours**. | Internal testing had yet to start on November 19. Orascom planned to compare quantities and cost against an executed project at common unit rates. The interview leaves the scoring formula and timing boundaries open. [Orascom interview notes](interview-orascom.md) |
| Abdelsalam, Ashmawi, and Nguyen, 2026 | Mean automated runtime of 42.3 seconds in five warm-start runs, versus 2.5–3.5 hours in three manual trials. Quantity validation exposed conduit-length discrepancies. | A BIM and language-model prototype for one electrical system. Sections 3.3 and 5.1–5.2 give raw figures that do not reconcile with the paper's stated percentage time saving and cost variance. Use the raw timings with their scope. [Buildings paper](https://www.mdpi.com/2075-5309/16/3/485) |
| Autodesk customer accounts | Windover reported more than 50% shorter quantity takeoff time with Forma Takeoff. IMC reported 40% shorter time with Assemble. | Customer stories published by Autodesk about distinct workflows. They offer context on digital takeoff and are separate from tests of Bobyard or Togal.AI. [Windover](https://construction.autodesk.com/resources/general-contractors-customer-stories/windover-construction-autodesk-takeoff) · [IMC](https://construction.autodesk.com/resources/customers/how-imc-construction-reduced-quantity-takeoff-time-by-40-percent/) |

The mid-quarter report reverses two RAG figures in one tab. Taiwo and colleagues report **5.2% for quality**, **9.4% for relevance**, and **4.8% for reproducibility** in construction-contract question answering. That study measured answer quality and did not time takeoffs. The original tabs and PDF are preserved as source snapshots. [Taiwo et al. preprint](https://arxiv.org/abs/2402.09939) · [Published paper](https://doi.org/10.1016/j.aej.2024.12.079)

Additional references from the working report cover [construction AI opportunities and challenges](https://arxiv.org/abs/2310.04427), [BIM-based quantity takeoff](https://doi.org/10.1016/j.autcon.2023.105155), [symbol detection in construction diagrams](https://doi.org/10.1007/s10032-024-00492-9), [symbolic planning literature](https://doi.org/10.1145/3729529), [Autodesk's takeoff productivity presentation](https://www.autodesk.com/autodesk-university/class/Increase-Your-Estimating-Productivity-by-25-with-Autodesk-Takeoff-2023), and [JLL's data center outlook](https://www.jll.com/en-ca/insights/market-outlook/global-data-centers).

## What the interviews add

**Orascom Construction.** The interview gives the team direct evidence about how a contractor plans to evaluate Bobyard. The speaker estimated that surveying uses roughly 30% of pricing labor hours and described checking about 10% of a third-party takeoff, then another 10% if a large gap appears. Thurston Hall’s 5% cutoff describes the deviation on each line item. Orascom’s 10% describes the share of work initially checked. The two figures explain different parts of quality control. [Orascom interview notes](interview-orascom.md) · [Local comparison](published-case/README.md)

**Lot feasibility and early design.** Juan Carlos Gallego Patiño described a vendor that reportedly cut the time to assemble lot constraints from roughly 8–10 hours of manual work, or one to two days elapsed, to about 20 minutes. The vendor's identity remains unconfirmed. Turning those constraints into feasible building massing and unit-mix options, or *cabidas*, remained an open problem for his team. This is useful context for discussing the limits of automation in preconstruction. The timing describes lot-constraint research. [Lot feasibility interview notes](interview-lot-feasibility.md)

## What is still unverified

- The November 19 Orascom meeting is documented from the original notes and transcript excerpts supplied by Veronica. The lot-feasibility interview is documented from Veronica’s earlier notes.
- Orascom's Bobyard pilot results and the effect of adaptation to Egyptian drawing conventions remain unverified. The project's published and practitioner evidence supports conclusions about specific takeoff tasks, review needs, and adoption decisions.
- UChicago Canvas requires sign-in, so the current course announcement, exact final presentation time, and submission status could not be confirmed there. The connected Outlook mailbox also requires reauthentication.
- The recovered project studied available AI tools. If ASI means artificial superintelligence, the recovered documents support discussing it as a future implication only.

Earlier drafting chats remain available in [Write AI Construction Section](https://chatgpt.com/c/6ad3a384-26dc-83e9-a065-ffea8af12019) and [Update report draft](https://chatgpt.com/c/6aeba6c9-c3e8-83e9-83bd-44acf29e7045).
