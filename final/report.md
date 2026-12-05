# What the Evidence Shows About AI Takeoff in Construction

Felix Vogel, Veronica Sokoloff Cortes, and Samih Sawiris  
University of Chicago · CMSC 13000, AI for All · Autumn 2026

## Abstract

Estimators use construction drawings to count and measure the materials in a bid. We compared claims about two takeoff tools with published studies and contractor accounts, asking whether faster takeoffs still saved time after someone checked the quantities. In a single-user study, two fire station plans took 37 minutes in Togal.AI including manual adjustments, compared with 155 minutes in On-Screen Takeoff. Bobyard customers also reported faster takeoffs, but their accounts leave the time spent on review unclear. On a separate building, 11 of 13 count items matched a contractor’s takeoff exactly, while 12 of 15 area quantities were lower. The evidence supports savings on specific tasks. How much estimator time either tool saves across a complete, checked bid remains open.

## 1. Research question and scope

**How well do Bobyard’s and Togal.AI’s time-saving claims hold up against studies and contractors’ experience once estimators check and correct the quantities?**

We began with the question of whether AI could reduce costs or speed up construction, especially for facilities such as data centers. We narrowed the inquiry to quantity takeoff because it has observable outputs. A takeoff may count fixtures, measure runs of duct or conduit, or calculate the area of a finish. Estimating adds costs, labor assumptions, and allowances to those quantities. A faster measurement step could help an estimating team prepare a bid sooner when that step limits the process.

## 2. Evidence and method

We reviewed each vendor’s claims alongside the study or customer account behind them. For each comparison we recorded the task, the baseline and where the clock stopped. We distinguished time to the first automated result, time through the operator’s corrections, and time through final bid approval. When a source left a step unspecified, we treated its duration as unknown. We counted the Togal marketing summary and its underlying experiment once [1–2].

Our firsthand evidence comes from practitioner interviews [6–7, 13]. Our numerical analysis uses 29 quantity pairs published by Sadeh and colleagues [3]. All takeoff timings come from the cited sources. Our team lacks professional estimating experience. Timing ourselves would mix the time needed to learn the work with the effect of the software. We assess how well those measurements support each claim within its original scope.

<!-- pagebreak -->

## 3. How the claims compare with reported time

![Figure 1. Time reductions for different takeoff tasks. The Togal headline and fire station result describe the same experiment. Sources [1–2, 4–5, 10].](../published-case/figures/claim-comparison.png)

**Togal.AI.** The vendor’s 76% headline holds for the two fire station plans in Marulanda and colleagues’ study. The same operator took 37 minutes with Togal, including adjustments, versus 155 minutes with On-Screen Takeoff. On the second sheet alone, initial processing took 23 seconds. The software missed a roof projection and counted some windows as doors. The corrected takeoff took 22 minutes. For the hotel plans the authors timed adjustments in both tools. On a ceiling plan, most work was manual in both programs, and the authors attributed the smaller time difference to practice [1–2].

A separate classroom study compared flooring takeoffs. Groups using Togal averaged 38.78 minutes versus 79.70 with Bluebeam. Both totals included a simulated change order and a check-and-sum step that averaged 4.15 versus 8.90 minutes. The accuracy difference was inconclusive. The result shows that the saving survived this particular check. Professional sign-off on a bid is a broader task [10, Table 1].

**Bobyard.** The company says its usual saving of 50–90% varies with trade, drawing quality and review effort. Elite Landscaping’s supervisor reported 20–30 minutes with Bobyard for takeoffs that used to take four to six hours. The vendor-published story gives no common stopping rule or time log for fixing errors [4–5].

<!-- pagebreak -->

## 4. How closely do the quantities agree?

Sadeh and colleagues [3, Table 1] published 29 contractor–Togal.AI quantity pairs from the same Thurston Hall architectural drawings. We calculated each signed difference as 100 × (Togal.AI − contractor) ÷ contractor. We then counted rows within illustrative absolute difference cutoffs of 2%, 5%, and 10%.

![Figure 2. Agreement with the contractor’s takeoff at the 5% cutoff. Source [3, Table 1].](../published-case/figures/quantity-agreement.png)

All 10 window counts and one of three door counts matched exactly. For one door type, Togal.AI returned 10 against six in the contractor’s takeoff (+66.67%). The median signed and absolute differences for counts were both 0%. Twelve of 15 area items came in below the reference. Their median signed difference was −3.38% and the median absolute difference was 3.49%.

At the illustrative 5% cutoff, 11 of 13 counts and 9 of 15 areas agreed with the contractor. The single length also fell outside the cutoff. Tightening the cutoff to 2% flags 13 of the 29 items, compared with nine at 5% and four at 10%. These are disagreements with the reference takeoff. The contractor’s quantities may also contain error.

Sadeh and colleagues describe checking and correcting markups before export, but provide no timing or item-by-item history of those corrections. Their results indicate where an estimator may need to look more closely. They cannot tell us how long it took to reach agreement. We found no comparable published line-item test for Bobyard in the sources reviewed. Customers’ confidence in the tool helps explain adoption, but leaves its error rate open [3–5, 9].

| Source | What “accurate” meant in that source |
| --- | --- |
| **Coastal using Togal [11]** | Coastal’s internal comparison reported 97% with its previous manual software and 98% with Togal. The account gives no line-item denominator or tolerance, so we cannot reproduce either score. |
| **Orascom evaluating Bobyard [6]** | Orascom proposed 98% as the threshold for accepting a pilot. The team had yet to score the tool at the time of our interview. |

<!-- pagebreak -->

## 5. What contractors experienced

### Orascom Construction and Bobyard

In our November 19 interview, Orascom described takeoff as a bottleneck. A complete manual survey of a fully designed project with 500–1,000 drawings could take about eight weeks even in a favorable case. The speaker estimated that surveying used about 30% of pricing labor. The first figure measures elapsed time and the second is a share of labor. The team saw faster takeoffs as a way to consider bids it would otherwise decline [6].

Orascom had shared Egyptian-format drawings with Bobyard and held workshops. Internal testing had yet to begin. The proposed pilot would reuse an executed project with known quantities and common unit rates. The target was 98% accuracy within 48 hours. The scoring formula and whether the clock covered corrections remained open. Orascom described checking about 10% of a third-party takeoff and expanding the sample when it found a large discrepancy. It expected estimators to challenge early Bobyard outputs and trust to develop over several months. The interview supplies an acceptance target and a reason for it. It supplies no realized time or money saving [6].

### Contractors already using the products

Elite Landscaping described greater confidence in its estimates and a rise from roughly two or three bids per week to four to six. Smith & Enright said it could accept estimating work it used to turn away. Select Painting’s commercial operations lead reported faster estimating with Togal. Its case also describes foremen using 3D views to see which walls to paint. These vendor-published accounts describe capacity and communication in the contractors’ own workflows. None specifies how many comparable jobs were timed through final review [5, 8–9].

### Earlier design decisions

In a separate interview, Juan Carlos Gallego Patiño reported that assembling parcel constraints had fallen from 8–10 hours to about 20 minutes with an unnamed vendor. He valued PromeAI for renderings and wanted to compare building layouts under setback, floor-area and parking limits. The notes give no measured rendering cost or layout-generation time. The 20-minute figure applies only to gathering constraints [7].

<!-- pagebreak -->

## 6. What the gains mean in practice

### From hours to dollars

Coastal Construction reports close to $1 million in first-year savings with Togal. Togal’s case study reports 14.5 hours saved per plan set and 13,920 hours per year across takeoff, file handling and collaboration. Dividing $1 million by 13,920 hours gives an implied value of about $72 per hour. This is our reconstruction of the headline. Neither source publishes payroll records, license and implementation costs, or time spent on final checks. Coastal also says it helped launch Togal. The two publications describe one company’s estimate of the value of released staff time [11–12].

For Bobyard, Elite’s bid volume and win rate describe changes in its business. They do not isolate profit attributable to the tool. Orascom’s suggestion that a successful pilot might reduce discrepancies from 3–5% of material cost to 1–2% was conditional. A discrepancy can run in either direction, and its reduction does not automatically produce a cash saving [5–6]. A comparable net figure would require verified estimator hours saved on equivalent work, the cost of those hours, software and implementation costs, and any downstream rework.

### What reliable project data could change

In a separate discussion with Constructora Bolívar, Urbex described internal APIs and a proposed connector that would identify a parcel and return its planning rules, restrictions and calculated building volumes. Urbex described using a language model to explain lot-specific results. The proposed connector would let another application retrieve current records when answering a question. The meeting established neither a completed external integration nor rights to train a new model on those records [13].

This points to a practical use for AI in early design. A team could quickly explore several massing options, then trace each option back to the parcel, the applicable rule and the calculation that produced it. A stale zoning record or a mismatched parcel would undermine even a persuasive explanation. To test whether faster iteration helps designers, a future study could compare how many feasible options professionals can verify in the same time. The interviews establish demand for this capability. Its effect on design time remains unmeasured [7, 13].

### Conclusion

The strongest evidence of time saved after corrections comes from bounded Togal takeoffs. Bobyard’s customers describe meaningful gains in bidding capacity, but their accounts leave the checking time and resulting accuracy uncertain. Across both tools, drawing type, operator experience and the point where the clock stops determine which savings claim a contractor can reasonably apply to the next job.

<!-- pagebreak -->

## References

1. Marulanda S., V. V., Lines, B., Kassa, R., Smithwick, J., & Sullivan, K. (2025). Togal.AI vs On-Screen Takeoff: A Comparative Analysis of Time Efficiency and Accuracy. *Simplar Journal of Applied Research and Practice*, 1(1). [Research paper with timing tables](https://simplarfoundation.org/wp-content/uploads/2025/12/Togal.AI-vs-On-Screen-Takeoff.pdf)
2. Togal.AI. (n.d.). University of Kansas finds Togal.AI 76% faster than OST for takeoff. [Vendor case study](https://www.togal.ai/case-study/ku-study-togal-vs-ost)
3. Sadeh, H., Geloso, D., & Todorov, D. (2026). Testing AI accuracy in quantity takeoff. *Proceedings of the Associated Schools of Construction 62nd Annual International Conference*. [Conference paper](https://storage.googleapis.com/cm-app-90d65.firebasestorage.app/ASC_2026_Papers/paper_157.pdf)
4. Bobyard. (n.d.). AI takeoff software for construction trades. [Product page](https://www.bobyard.com/solutions/takeoffs)
5. Bobyard. (n.d.). Elite Landscaping customer story. [Vendor-published account](https://www.bobyard.com/customer/how-elite-landscaping-boosted-win-rate-75-percent-with-bobyard/)
6. Orascom Construction. (November 19). Interview on quantity takeoff and a planned Bobyard pilot. Unpublished project interview and transcript excerpts supplied by the team.
7. Gallego Patiño, J. C. (n.d.). Interview on lot feasibility and early design. Unpublished project interview notes.
8. Togal.AI. (n.d.). Select Painting accelerates takeoffs and wins more work with Togal.AI. [Vendor-published customer account](https://www.togal.ai/case-study/select-painting)
9. Marden, S. (2026). How Smith & Enright transformed their bidding process with Bobyard. [Vendor-published customer interview](https://www.bobyard.com/blogs/how-smith-enright-transformed-their-bidding-process-with-bobyard)
10. Zhao, Lin, and Na (2025). Integrating AI in construction estimation education: a comparative study of Togal AI and Bluebeam Revu 20. *European Journal of Education*. [Study and timing table](https://doi.org/10.1111/ejed.70287)
11. Togal.AI. Coastal Construction saves $1M in first year using Togal. [Customer case and annualized figures](https://www.togal.ai/case-study/coastal-construction-case-study)
12. Coastal Construction. Coastal Construction wins national innovation award for using A.I. on iconic real estate projects. [Contractor account and relationship to Togal](https://coastalconstruction.com/coastal-construction-wins-national-innovation-award-for-using-a-i-on-iconic-real-estate-projects/)
13. Urbex and Constructora Bolívar. Team meeting notes on lot data, a proposed connector and planning workflows. Unpublished project notes. [Urbex public product description](https://www.urbex.com.co/)
