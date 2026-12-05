# What the Evidence Shows About AI Takeoff in Construction

Felix Vogel, Veronica Sokoloff Cortes, and Samih Sawiris  
University of Chicago · CMSC 13000, AI for All · Autumn 2026

## Abstract

Quantity takeoff turns construction drawings into quantities that estimators use to prepare bids. This study compares published evaluations, vendor material, and practitioner interviews. A published Togal.AI comparison reported approximately 70% time savings on selected architectural plans. A local reanalysis of 29 published quantity pairs from a separate project found that 11 of 13 counts and 9 of 15 areas fell within 5% of the contractor’s values. Orascom’s interview explains why contractors test these tools and how estimator review fits into that process. The evidence concerns specific workflows. The effect on data center construction costs and completion dates remains open.

## 1. Research question and scope

**What does existing evidence show about the speed and accuracy of AI-assisted quantity takeoff, and what do contractors still need to verify before using the results in a bid?**

We began with the question of whether AI could reduce costs or speed up construction, especially for facilities such as data centers. We narrowed the inquiry to quantity takeoff because it has observable outputs. A takeoff may count fixtures, measure runs of duct or conduit, or calculate the area of a finish. Estimating adds costs, labor assumptions, and allowances to those quantities. A faster measurement step could help an estimating team prepare a bid sooner when that step limits the process.

## 2. Evidence and method

We compared academic evaluations, vendor materials, and notes from interviews with Orascom Construction and Juan Carlos Gallego Patiño. We examined which task each source covered, what it used as a baseline, whether reviewers corrected the output, and what the reported number measured. We treated the Togal.AI summary of University of Kansas research as a vendor account of related work. The project team used those public and practitioner sources for Bobyard and Togal.AI performance. For the local analysis, we recalculated deviations directly from published pairs of contractor and Togal.AI quantities [3].

Our comparison distinguishes observations, marketing claims, and pilot targets. The studies vary in their drawings, users, units, and comparison methods. We use them to identify where the evidence converges and where it leaves questions for a contractor to test.

<!-- pagebreak -->

## 3. Published and vendor evidence

Victoria and Brian [1] compared Togal.AI with On-Screen Takeoff. Their study involved a first-time user working on selected architectural plans and recorded manual adjustment time. The authors reported approximately 70% time savings, with quantities within 5% of the comparison software. Togal.AI’s account of the related University of Kansas work [2] reports up to 76% time savings on a fire station case and about 22% on a more complex reflected ceiling plan. The spread between those cases suggests that the type of drawing matters. Both figures come from the vendor’s account of that research.

Sadeh, Geloso, and Todorov [3] compared Togal.AI output with an existing contractor takeoff for a commercial building. Eleven of 13 count items matched exactly. Twelve of 15 area quantities were below the contractor figures. The authors excluded the single length item from their comparisons by measurement type. The result gives a reason to check area measurements closely on similar plans, especially when tracing boundaries is more involved.

Bobyard’s product page [4] advertises a typical 50–90% reduction in takeoff time, depending on trade, drawing quality, and the review process. Its Elite Landscaping customer story [5] describes 20–30 minutes for work that had previously taken four to six hours. The vendor publishes both figures. The customer story gives an example with a narrower scope than a test across contractors or trades.

| Evidence | What the number describes |
| --- | --- |
| **Academic timing comparison [1]** | About 70% shorter time against On-Screen Takeoff on selected architectural plans, with manual adjustment recorded. |
| **Vendor account of related Togal research [2]** | Up to 76% shorter time on a fire station case and about 22% on a reflected ceiling plan. |
| **Academic accuracy comparison [3]** | 11 of 13 counts matched the contractor estimate exactly. For area quantities, 12 of 15 were lower. |
| **Bobyard vendor and customer material [4–5]** | A vendor range of 50–90% shorter takeoff time and one reported landscaping workflow comparison. |

Drawing complexity, operator practice, takeoff scope, and the time spent on review affect these comparisons. Some sources time corrected outputs, while others leave the amount of checking unclear. The figures therefore describe the conditions of their respective studies and accounts.

<!-- pagebreak -->

## 4. Local reanalysis of the Thurston Hall case

Sadeh and colleagues [3, Table 1] published 29 contractor–Togal.AI quantity pairs from the same Thurston Hall architectural drawings. We calculated each signed difference as 100 × (Togal.AI − contractor) ÷ contractor. We then counted rows within illustrative absolute difference cutoffs of 2%, 5%, and 10%.

![Figure 1. Agreement with the contractor’s takeoff at the 5% cutoff. Source [3, Table 1].](../published-case/figures/quantity-agreement.png)

All 10 window counts and one of three door counts matched exactly. For one door type, Togal.AI returned 10 against six in the contractor’s takeoff (+66.67%). The median signed and absolute differences for counts were both 0%. Twelve of 15 area items came in below the reference. Their median signed difference was −3.38% and the median absolute difference was 3.49%.

![Figure 2. Line items flagged when the allowed difference changes. The bars include the single length item. Source [3, Table 1].](../published-case/figures/review-cutoffs.png)

At 5%, 84.6% of counts and 60.0% of area items were within the cutoff, a gap of 24.6 percentage points on these drawings. The 2%, 5%, and 10% cutoffs flag 13, 9, and 4 of the 29 items, respectively. The analysis describes agreement with the contractor’s takeoff on one building, with one length item. Timing and cost evidence come from separate sources.

<!-- pagebreak -->

## 5. Practitioner evidence

### Orascom Construction

In the November 19 interview [6], Orascom described about eight weeks as a best-case elapsed duration for a complete manual takeoff on a moderately sized, fully designed project with 500–1,000 drawings. Staffing and the amount of review included were unspecified. In a separate estimate, the speaker put surveying at about 30% of pricing labor hours. Orascom also described declining some bids when takeoff could not fit the client’s schedule.

Internal Bobyard testing had yet to start on November 19. The planned pilot would compare Bobyard’s takeoff with known quantities and cost from an already-executed project, using the same unit rates. The package would cover architectural, civil, and electromechanical drawings. The discussion mentioned 95% or 98% accuracy within 48 hours and later identified 98% as the milestone. The scoring formula, when the clock would start, and whether review would count toward the 48 hours remained unspecified. Orascom had supplied Egyptian-format drawings to help Bobyard adapt its model.

The interview described three levels of takeoff work. The first is counting items and producing a bill of materials. The second requires engineering knowledge, for example converting measured duct lengths to tonnage. The third concerns quantities or design decisions from incomplete drawings. An evaluation that combines all three could hide differences in where the tool succeeds and what evidence the estimator must supply.

For third-party takeoffs, Orascom described manually checking about 10% of the work and checking another 10% if the first sample revealed a large gap. The speaker anticipated spot checks of early Bobyard outputs. The interview leaves the threshold for expanding a check to the reviewer’s judgment.

### Lot feasibility and early design

Juan Carlos Gallego Patiño [7] reported that a vendor reduced the time required to assemble parcel constraints from approximately 8–10 hours to around 20 minutes. The interview did not identify the vendor or document a timing protocol. His team still wanted a tool to produce feasible building layouts, or *cabidas*, from constraints such as setbacks, permitted floor area, and parking requirements. This example concerns early lot research. It illustrates a related preconstruction problem where one faster step leaves design decisions for the next stage.

<!-- pagebreak -->

## 6. Discussion and conclusion

### Where the findings agree

The published timing comparison and vendor cases identify a plausible benefit on bounded takeoff tasks. Our Thurston Hall comparison illustrates why the definition of accuracy matters. Counting each line equally shows that 20 of 29 quantities fall within 5% of the contractor reference. Pricing quantity differences at a common unit rate would answer a different question about their effect on bid value. That calculation requires unit prices, which the Thurston Hall table lacks. Orascom discussed common unit rates and left its 98% scoring rule open.

### What a contractor would need to measure

The 5% cutoff in our analysis flags a difference on an individual line. Orascom’s 10% check describes how much of a third-party takeoff its team initially reviews. To measure the time and reliability of an actual pilot, an evaluator would record elapsed time and estimator labor separately, include corrections, and report errors by trade and unit. Evaluating adaptation to Egyptian drawings would require testing on the same held-out set with the same scoring rules before and after adaptation.

### Implications for cost and data centers

Takeoff can be a constraint on bid preparation, especially when several bids compete for estimator time. A reduction in takeoff time could give a firm more capacity to review or bid on projects. Measuring financial savings would also require estimator labor, implementation, software, review, and rework costs. Measuring a change in construction completion time would require evidence about whether estimating affected the project schedule. The evidence collected here concerns architectural takeoff studies and practitioner accounts. It does not establish savings on a data center project.

We expect AI-assisted takeoff to be most useful when drawings have clear symbols and boundaries and when reviewers can trace the output back to the source. Incomplete designs and work that spans multiple sheets are likely to require more review. The most defensible conclusion is that the literature shows time savings in specific settings, while the interviews explain why contractors still evaluate accuracy, review effort, and workflow fit before expanding adoption.

<!-- pagebreak -->

## References

1. Victoria, M. S., & Brian, L. (2026). Togal.AI versus On-Screen Takeoff. *Construction Research Congress 2026*, 889–899. [ASCE paper](https://ascelibrary.org/doi/10.1061/9780784486986.086)
2. Togal.AI. (n.d.). University of Kansas finds Togal.AI 76% faster than OST for takeoff. [Vendor case study](https://www.togal.ai/case-study/ku-study-togal-vs-ost)
3. Sadeh, H., Geloso, D., & Todorov, D. (2026). Testing AI accuracy in quantity takeoff. *Proceedings of the Associated Schools of Construction 62nd Annual International Conference*. [Conference paper](https://storage.googleapis.com/cm-app-90d65.firebasestorage.app/ASC_2026_Papers/paper_157.pdf)
4. Bobyard. (n.d.). AI takeoff software for construction trades. [Product page](https://www.bobyard.com/solutions/takeoffs)
5. Bobyard. (n.d.). Elite Landscaping customer story. [Vendor-published account](https://www.bobyard.com/customer/how-elite-landscaping-boosted-win-rate-75-percent-with-bobyard/)
6. Orascom Construction. (November 19). Interview on quantity takeoff and a planned Bobyard pilot. Unpublished project interview and transcript excerpts supplied by the team.
7. Gallego Patiño, J. C. (n.d.). Interview on lot feasibility and early design. Unpublished project interview notes.
