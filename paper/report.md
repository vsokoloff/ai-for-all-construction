# What the Evidence Shows About AI Takeoff in Construction

Felix Vogel, Veronica Sokoloff Cortes, and Samih Sawiris  
University of Chicago · CMSC 13000, AI for All · Autumn 2026

## Abstract

At Thurston Hall, only one of five ceiling finish quantities from Togal.AI fell within 5% of the contractor’s reference, compared with four of five floor finishes and four of five exterior finishes. Twelve of the 15 quantities were lower than the reference. The single length item, base finish, was 79% below the contractor’s quantity. These results suggest a risk of carrying too little material into a bid at fixed unit prices. Our reanalysis covers one building and does not measure bid prices. In a separate two-plan study, Togal.AI took 37 minutes including adjustments versus 155 with On-Screen Takeoff. Bobyard customers reported faster takeoffs, with limited detail on review time.

**Keywords** · Quantity takeoff, construction estimating, preconstruction, artificial intelligence

## 1. Introduction

A quantity takeoff may count doors and fixtures, measure runs of duct or conduit, or calculate areas of finishes. Estimating adds costs, labor assumptions, and allowances to those quantities. A faster measurement step could help a team prepare a bid sooner when takeoff limits the process. Missing items, incorrect quantities, and rework can reduce the time saved.

We ask two questions. How much time do AI-assisted workflows save on 2D drawings when the clock includes estimator checks and corrections? How does agreement with a reference takeoff vary for counts, lengths, and areas? We focus on Togal.AI and Bobyard. We compare timing claims with the tasks that produced them, recalculate agreement in a published project, and describe a protocol for a future paired trial.

## 2. Related work

Marulanda and colleagues compared Togal.AI with On-Screen Takeoff on selected architectural plans and timed manual adjustments [1]. Togal's University of Kansas summary cites the same fire-station experiment [2]. Zhao and colleagues compared Togal with Bluebeam in a classroom flooring exercise that included a checking step [10]. Sadeh and colleagues compared contractor and Togal quantities from a single project and report the paired line items [3]. Bobyard's product page and customer stories describe trade takeoff and bidding outcomes [4–5, 9]. The sources differ in operator experience, scope, and what their clocks cover.

<!-- pagebreak -->

## 3. Methods

**Timing evidence.** For each comparison we recorded the task, baseline, and stopping point. We distinguished time to the first automated output, time including checks or manual adjustments, and time through final bid approval. A step absent from the source remains unknown. For comparisons with two reported durations we calculated time saved as 100 × (manual minutes − assisted minutes) ÷ manual minutes. We treated the Togal fire-station headline and its source study as one observation [1–2]. The review uses the team's documented sources and is descriptive. We report individual cases because they differ in scope and timing.

**Quantity agreement.** We used the 29 contractor–Togal.AI pairs in Sadeh and colleagues' Table 1 [3]. Signed deviation is 100 × (Togal.AI − contractor) ÷ contractor. By measurement type, we report signed and absolute deviations, exact matches, and the shares within 2%, 5%, and 10% before rounding. For the area items, we used an exploratory exact sign test that excludes ties. Under independent, equally likely directions, 12 of 15 below reference gives a two-sided p = 0.0352. The items share one building and may share error sources. We therefore describe how often each finish type falls within an illustrative 5% band and how far it differs in either direction.

**Practitioner evidence.** We drew on three conversations. In the November 19, 2026 Orascom Construction interview, we asked about manual takeoff time, estimator checks, and the planned Bobyard pilot’s acceptance criteria. Granola notes and transcript excerpts identify the contractor but group speakers under one label, leaving the participant count and individual job titles unverified [6].

On November 23, 2026, Veronica Sokoloff Cortes discussed rendering and the time needed to gather parcel constraints with design practitioner Juan Carlos Gallego Patiño and Constructora Bolívar advanced analytics team member Guillermo Umaña Ramírez. The December 3, 2026 demonstration included Urbex co-founder Alejandro, technical team member Nicolás, and Umaña Ramírez from Constructora Bolívar. Veronica asked how the assistant used parcel context and what the proposed connector would return. We summarized both design conversations from Granola meeting notes [7, 13].

## 4. Experimental setup

The Thurston Hall reanalysis contains 13 counts, 15 areas, and one length from the same architectural drawing set. We analyzed the published quantities after the source study's markup checks and corrections. The source supplies no timing or correction history for the individual rows [3].

The exploratory synthetic pilot used one general-purpose vision-model invocation on two generated plans. Each plan had two count, two length, and two area tasks. The drawing generator provided reference quantities. The pilot saved first-pass outputs only [14].

We rely on published timing comparisons for takeoff performance. The team set aside an earlier classroom trial because timing students would combine the time needed to learn estimating with the effect of the software. Its drawing packet is available as a record of the proposed procedure [15].

<!-- pagebreak -->

## 5. Results

### 5.1 Time through checks and corrections

![Figure 1. Published takeoff timings and Bobyard's vendor-reported figures. The Togal fire-station headline uses the same case as the first comparison. Sources [1–2, 4–5, 10].](../published-case/figures/claim-comparison.png)

One first-time operator used both tools in Marulanda and colleagues’ study. Across two fire-station plans, Togal.AI generated initial quantities in 1.20 minutes and took 37 minutes through adjustment, versus 155 minutes with On-Screen Takeoff. About 35.8 minutes elapsed after generation. The study did not time each review activity. On the mostly manual ceiling-plan control, the elapsed times were 16.70 and 21.67 minutes, respectively. The authors suggest that practice may explain part of that difference [1–2].

In the classroom study, 60 students worked in groups of three. Initial software assignment followed course section. Groups averaged 38.78 minutes with Togal and 79.70 with Bluebeam, including a simulated change order and a check-and-sum step (4.15 versus 8.90 minutes). The accuracy difference was inconclusive [10, Table 1].

Bobyard advertises a 50–90% time saving that it says varies with trade, drawing quality, and review effort. Elite Landscaping reported 20–30 minutes with Bobyard for takeoffs that previously took four to six hours. The vendor-published account leaves the comparison's stopping rule and correction time unspecified [4–5].

<!-- pagebreak -->

### 5.2 Ceiling finishes exceeded the review cutoff most often

Using an illustrative ±5% cutoff, only one of five ceiling finishes agreed with the contractor at Thurston Hall. Four of five floor finishes and four of five exterior finishes met that cutoff. The median absolute differences were 5.49% for ceilings, 3.49% for floors, and 1.69% for exterior finishes. Sadeh and colleagues ranked signed deviations by finish type. Our comparison measures distance from the reference in either direction. All five ceiling and all five floor items were lower than the contractor’s quantities, compared with two of five exterior items [3].

![Figure 2. Signed percentage difference from the contractor by finish type. Bars inside the shaded band fall within 5% of the reference. Source [3, Table 1].](../published-case/figures/area-direction.png)

Base finish, the only length item, came in at 2,699.32 ft versus 12,978 ft, a shortfall of 10,278.68 ft (79.20%). Window counts matched exactly for all 10 types. Two of three door counts differed, including one overcount of 10 versus six. The 20 of 29 items within 5% measure agreement across the whole list and leave the direction and magnitude of individual discrepancies unstated [3].

**Table 1.** Line items within each absolute deviation cutoff [3].

| Measurement type | Exact | Within 2% | Within 5% | Within 10% |
| --- | --- | --- | --- | --- |
| Count | 11/13 | 11/13 | 11/13 | 12/13 |
| Area | 0/15 | 5/15 | 9/15 | 13/15 |
| Length | 0/1 | 0/1 | 0/1 | 0/1 |

**Hotel cross-check.** On two hotel plans, three of five initial Togal quantities were within 5% of the final On-Screen Takeoff quantities. All five met that cutoff after adjustment. The operator also corrected the manual reference after finding discrepancies during the Togal review. The final agreement therefore measures reconciliation between workflows. Independent accuracy remains unknown [1, Tables 6–7].

### 5.3 Synthetic pilot

One GPT-6.1 Terra invocation returned all 12 reference quantities exactly on the two synthetic plans. The saved run includes no timing, human review, or manual comparison. It verifies that the first-pass quantities from this run can be scored against the known drawing geometry [14].

<!-- pagebreak -->

## 6. Discussion

### 6.1 Implications for estimating teams

At fixed positive unit prices, an understated quantity lowers the corresponding bid line if it goes uncorrected. A contractor awarded the job could then have less money budgeted for that item than the work requires. Thurston Hall gives no unit prices or bid outcomes, so the cash exposure remains unknown. The fire station and classroom studies show that time savings can survive some review steps [1, 3, 10].

Li and colleagues measured the cost of checking a separate research system for concrete bridge quantities. Two bridge design professionals reviewed the same 18 drawing sets. Verification averaged 175 seconds per set, and mean concrete-volume error fell from 23.94% before review to 2.98% afterward. These times cover verification of extracted parameters in the bridge system. Its results cannot establish how long Bobyard or Togal takes through bid approval [18, §3.4].

Orascom estimated that surveying used roughly 30% of pricing labor and could take about eight weeks on a fully designed 500–1,000 drawing project in a favorable case. It described checking roughly 10% of a third-party takeoff and proposed a Bobyard target of 98% accuracy within 48 hours. Coastal reported 97% with prior software and 98% with Togal. Neither account defines the denominator or tolerance, and Orascom’s pilot outcome remains unverified [6, 11].

Elite Landscaping and Smith & Enright described greater bidding capacity with Bobyard. Select Painting reported quicker estimating with Togal [5, 8–9]. Coastal reported close to $1 million in first-year savings and helped launch Togal. The vendor's 13,920 annual hours saved across takeoff, file handling, and collaboration imply roughly $72 per hour at that headline value. Software, implementation, and final-review costs are unspecified. Estimating net savings would require those costs and verified labor and rework time on comparable jobs [11–12].

The lot-feasibility conversations suggest a way to make outputs easier to review. Trace a quantity back to its plan, schedule, or dimension chain so a reviewer can check where it came from. For example, a window-area total can be checked against the opening counts on the floor plans and the dimensions in the schedule [7, 13, 15].

### 6.2 Limitations

The timed comparisons cover selected tasks and operators. Thurston Hall contributes one project and one length measurement, with no item-level time through review. The vendor accounts offer little detail on equivalent jobs or stopping rules. This evidence leaves tool-to-tool rankings, full bid turnaround, and downstream construction costs uncertain.

A second limitation is that we did not isolate the effect of the model from the workflow around it, or measure the cost of either. Handoff-H1 combines specialized vision models with agents that read plans and call measurement tools. Its vendor-authored benchmark found higher material coverage but lower quantity precision than independent estimators. That comparison cannot tell us how much improvement came from training rather than from the tools and workflow [16]. The reported $1 million in the Coastal case was a savings claim, not the price of the software [11–12].

<!-- pagebreak -->

## 7. Conclusion and future work

AI-assisted takeoff can save time after checks on some bounded tasks. At Thurston Hall, the direction of area deviations suggests a risk of underpricing affected bid lines. Future field research could ask professional estimators to run matched workflows, with an independently checked reference, and track review time and signed differences across projects. With unit prices, that comparison could estimate how corrections change the bid.

We would also test whether a model fine-tuned on estimator corrections improves the same takeoff workflow. Bridgewater AIA Labs offers an example in another industry. The team used Thinking Machines Lab's Tinker platform to fine-tune Qwen3-235B with expert-labeled financial documents. Across six held-out tasks, it reported 84.7% average accuracy versus 78.2% for GPT-5.5 and a “13.8x reduction in inference costs per task” [17]. That is a finance result, not a prediction for construction.

For takeoff, we would test a frontier model, a smaller open-weight base model, and the same smaller model fine-tuned on estimator corrections. All three would use the same tools, rules, and review process on unseen projects. The base-versus-tuned comparison isolates what training adds; the frontier comparison asks whether the smaller specialist can reduce human correction time without missing more items or producing worse quantities. We would track text and image tokens across all calls, including retries, or GPU time for self-hosting. We would compare cost per takeoff that passes review, counting estimator time and spreading labeling, training, and maintenance over the expected number of jobs. A verified subscription or contract quote would serve as the commercial comparison.

**Data and code availability.** The repository contains the analysis scripts, extracted quantities and timing sources, pilot records, and archived classroom packet. [Study repository](https://github.com/vsokoloff/ai-for-all-construction)

<!-- pagebreak -->

## References

1. Marulanda S., V. V., Lines, B., Kassa, R., Smithwick, J., & Sullivan, K. (2025). Togal.AI vs On-Screen Takeoff: A Comparative Analysis of Time Efficiency and Accuracy. *Simplar Journal of Applied Research and Practice*, 1(1). [Research paper with timing tables](https://simplarfoundation.org/wp-content/uploads/2025/12/Togal.AI-vs-On-Screen-Takeoff.pdf)
2. Togal.AI. (n.d.). University of Kansas finds Togal.AI 76% faster than OST for takeoff. [Vendor case study](https://www.togal.ai/case-study/ku-study-togal-vs-ost)
3. Sadeh, H., Geloso, D., & Todorov, D. (2026). Testing AI accuracy in quantity takeoff. *Proceedings of the Associated Schools of Construction 62nd Annual International Conference*. [Conference paper](https://storage.googleapis.com/cm-app-90d65.firebasestorage.app/ASC_2026_Papers/paper_157.pdf)
4. Bobyard. (n.d.). AI takeoff software for construction trades. [Product page](https://www.bobyard.com/solutions/takeoffs)
5. Bobyard. (n.d.). Elite Landscaping customer story. [Vendor-published account](https://www.bobyard.com/customer/how-elite-landscaping-boosted-win-rate-75-percent-with-bobyard/)
6. Orascom Construction. (2026, November 19). Interview on quantity takeoff and a planned Bobyard pilot. Unpublished Granola meeting notes and transcript excerpts.
7. Gallego Patiño, J. C. (2026, November 23). Meeting on lot feasibility and early design. Unpublished Granola meeting notes.
8. Togal.AI. (n.d.). Select Painting accelerates takeoffs and wins more work with Togal.AI. [Vendor-published customer account](https://www.togal.ai/case-study/select-painting)
9. Marden, S. (2026). How Smith & Enright transformed their bidding process with Bobyard. [Vendor-published customer interview](https://www.bobyard.com/blogs/how-smith-enright-transformed-their-bidding-process-with-bobyard)
10. Zhao, Lin, and Na (2025). Integrating AI in construction estimation education: a comparative study of Togal AI and Bluebeam Revu 20. *European Journal of Education*. [Study and timing table](https://doi.org/10.1111/ejed.70287)
11. Togal.AI. Coastal Construction saves $1M in first year using Togal. [Customer case and annualized figures](https://www.togal.ai/case-study/coastal-construction-case-study)
12. Coastal Construction. Coastal Construction wins national innovation award for using A.I. on iconic real estate projects. [Contractor account and relationship to Togal](https://coastalconstruction.com/coastal-construction-wins-national-innovation-award-for-using-a-i-on-iconic-real-estate-projects/)
13. Urbex and Constructora Bolívar. (2026, December 3). Demonstration and discussion on lot data and a proposed connector. Unpublished Granola meeting notes. [Urbex public product description](https://www.urbex.com.co/)
14. Vogel, F., Sokoloff Cortes, V., & Sawiris, S. (2026). Synthetic quantity takeoff pilot. [Procedure and saved outputs](https://github.com/vsokoloff/ai-for-all-construction/tree/main/benchmark#completed-pilot)
15. Library of Congress. Historic American Buildings Survey drawings for Matsell Cottage, 182 Zane Street, 19 Winters Lane, and the Lockmaster's House at Lock and Dam No. 11. [Survey citations and paired trial protocol](https://github.com/vsokoloff/ai-for-all-construction/tree/main/benchmark/real-drawings#drawing-sources)
16. Handoff. (2026). Handoff-H1: An Orchestrated Vision-Agent System for Material Quantity Takeoff from Construction Blueprints. [Preprint, Table 1 and limitations](https://arxiv.org/html/2608.15032v1)
17. Su, S., Zhu, K., Xiao, E., Alur, R., & Kang, D. (2026). Learning to Replicate Expert Judgment in Financial Tasks. Bridgewater AIA Labs, in collaboration with Thinking Machines Lab. [Study and training recipe](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/)
18. Li, Y., Tian, B., Liu, Q., Zhao, Y., Liu, B., Yu, J., Gong, X., Qian, W., & Chen, W. (2026). A Knowledge-Driven Intelligent Agent for Automated Quantity Checking of Concrete Bridge Structures. *Applied Sciences*, 16(18), 9366. [Verification experiment, section 3.4](https://doi.org/10.3390/app16189366)
