# Reanalyzing the Thurston Hall takeoff

This small local comparison uses 29 pairs of published quantities from the same construction project. In the original study, Sadeh, Geloso, and Todorov compared Togal.AI with contractor takeoff quantities for Thurston Hall at Utica University. The local analysis recalculates deviations and asks how many items would be flagged for review at different thresholds. [Original paper, Table 1](https://storage.googleapis.com/cm-app-90d65.firebasestorage.app/ASC_2026_Papers/paper_157.pdf#page=4)

## Direction of the discrepancies

Togal.AI was below the contractor on 12 of 15 area items, including all five floor finishes and all five ceiling finishes. The median signed area deviation was −3.38%. The only length item, Type RB 1 base finish, came in at 2,699.32 ft against 12,978 ft, a 79.20% shortfall. If carried into a bid at the same positive unit rates, these discrepancies would lower the affected lines. The source provides no unit rates or bid outcomes. [Signed area deviations (PDF)](figures/area-direction.pdf) · [Original quantities](thurston-hall-table-1.csv)

Run `python3 analyze.py` to reproduce the exploratory exact sign test for area items. It excludes ties and calculates the probability of 12 or more items coming in below the reference when each of 15 independent items is equally likely to be higher or lower. The one-sided p-value is 0.0176 and the two-sided p-value is 0.0352. The direction is suggestive because the items share a drawing set and may share sources of error.

## Open or reproduce the results

- [Editable Excel analysis](thurston-hall-analysis.xlsx) contains all 29 published pairs, row-level formulas, and both charts.
- [Source quantities](thurston-hall-table-1.csv) contain the contractor and Togal.AI values from Table 1 in original order, with a numbered row for cross-checking.
- [Line-item results](line-item-results.csv) show the difference in original units, signed and absolute percentage deviations, and whether each item exceeds a 5% review threshold.
- [Summary by unit](summary-by-unit.csv) can be opened in Numbers, Excel, or a text editor. [Area by finish](area-by-finish.csv) reports the share within 5% as a count and denominator, the number below reference, and median absolute deviation. To recreate these outputs from the source CSV, open a terminal in this folder and run `python3 analyze.py`. The script uses Python's standard library.

For each row, calculate **100 × (Togal.AI − contractor) ÷ contractor**. Take the absolute value when applying a threshold. In Excel, enter `=(F2-E2)/E2` in G2, format the column as Percentage, and fill down to row 30. The analysis uses the unrounded deviations for threshold decisions.

## Comparison of time-saving claims

The [time comparison](figures/claim-comparison.pdf) draws on two academic studies, Togal’s summary of the fire station case, Bobyard’s product page, and Elite Landscaping’s reported times. The [source CSV](takeoff-time-evidence.csv) records the original numbers, units, comparison software, timing boundaries, and URLs. The mostly manual ceiling control took 16.70 versus 21.67 minutes. The authors suggest practice could account for some of the difference. Run `python3 plot_takeoff_time_evidence.py` to rebuild the figure. The [report](../paper/report.pdf) relates these timings to the accuracy results below.

## Which claims do the numbers support?

The [evidence map](figures/claim-support.pdf) covers eight selected claims in [claim-support.csv](claim-support.csv). Each row identifies its source by the key in the [report bibliography](../final/references.bib), the kind of evidence behind the number, and the unresolved outcome. “Open” means the reviewed sources contain no numerical outcome for the named task. Run `python3 plot_claim_support.py` to regenerate the PDF and PNG with Matplotlib.

Two additional calculations use the existing data. In the classroom study, (8.90 − 4.15) / (79.70 − 38.78) = 11.6% of the time difference came from checking and summing. For Thurston Hall, grouping square-foot rows by finish type and counting absolute differences greater than 5% yields four of five ceiling items, one of five floor items and one of five exterior items.

## What changed during review?

The [hotel source quantities](hotel-review.csv) reproduce all five classifications in Table 7 of Marulanda and colleagues. For each stage, calculate 100 × |Togal − final On-Screen Takeoff| / final On-Screen Takeoff. Applying the same 5% cutoff to both stages gives 3/5 before adjustment and 5/5 afterward. The operator corrected the On-Screen Takeoff reference after finding discrepancies while adjusting Togal. The five final agreements therefore reflect reconciliation between tools. An independent accuracy check would require a separately established reference. [Primary study, Tables 6–7](https://simplarfoundation.org/wp-content/uploads/2025/12/Togal.AI-vs-On-Screen-Takeoff.pdf#page=13)

For the fire station, Tables 3–4 give first results in 48.70 and 23.28 seconds. Subtracting their sum in minutes from Table 2’s rounded 37 minutes gives about 35.8 minutes after initial generation. Subtracting 37 from the 155-minute manual baseline gives 118 minutes saved across the two sheets. [Primary study, Tables 2–4](https://simplarfoundation.org/wp-content/uploads/2025/12/Togal.AI-vs-On-Screen-Takeoff.pdf#page=9)

## Thurston Hall figures

1. **How closely did Togal.AI match?** The bars show how many counts and areas matched exactly, differed by up to 5%, or were flagged. The door example shows both original quantities. The signed difference for every item is available in the workbook and CSV. [PDF](figures/quantity-agreement.pdf) · [PNG](figures/quantity-agreement.png)
2. **A stricter cutoff flags more items.** Each bar shows the number of items that differ from the contractor’s quantity by more than the cutoff. All 29 line items are included. [PDF](figures/review-cutoffs.pdf) · [PNG](figures/review-cutoffs.png)

To regenerate the figures, run `python3 plot_figures.py` with Matplotlib installed. This script reads the original quantity pairs and uses the same calculations as the CSV summaries.

## Results

| Type | Exact | Within 2% | Within 5% | Within 10% |
| --- | --- | --- | --- | --- |
| Count | 11/13 | 11/13 | 11/13 | 12/13 |
| Area | 0/15 | 5/15 | 9/15 | 13/15 |
| Length | 0/1 | 0/1 | 0/1 | 0/1 |

The 2%, 5%, and 10% cutoffs flag **13, 9, and 4 items** respectively. At 5%, 84.6% of counts and 60.0% of areas are within the cutoff, a 24.6 percentage-point gap on these drawings. Areas have a median absolute deviation of 3.49%. All ten window counts match exactly, and one of three door counts does. Type G doors came back as 10 units with Togal.AI and six in the contractor takeoff, a difference of four units (+66.67%).

The contractor takeoff is the reference. The thresholds are illustrative review rules for this comparison. The source covers one project, and the paper does not report timing for these 29 items. This reanalysis describes agreement with the published reference and how the choice of threshold changes the review list.
