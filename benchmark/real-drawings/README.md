# Archived classroom takeoff protocol

The study team set this classroom proposal aside. Student timings would combine learning to estimate with the effect of the software. The packet preserves the drawings, task cards, and procedures from that proposal. A field comparison of professional performance would use experienced estimators and an independently checked reference.

The original classroom design called for two operators, one coordinator, and two workflows per drawing. The [participant task cards](TASKS.md) define 24 quantities across the four cases.

## Run order

| Round | Drawing and case | Operator A | Operator B |
| --- | --- | --- | --- |
| 1 | [R1 Matsell Cottage](drawings/R1-matsell-cottage.pdf), single floor | R1-M · Manual | R1-A · AI-assisted |
| 2 | [R3 Winters Lane](drawings/R3-winters-lane.pdf), two floors on one page | R3-A · AI-assisted | R3-M · Manual |
| 3 | [R2 Zane Street](drawings/R2-zane-street.pdf), single floor | R2-A · AI-assisted | R2-M · Manual |
| 4 | [R4 Lockmaster’s House](drawings/R4-lockmasters-house.pdf), two sheets and schedules | R4-M · Manual | R4-A · AI-assisted |

Both operators should practice once with both methods before round 1. The repo has a [synthetic practice sheet](../sheets/P.pdf). In the manual runs, both operators use a PDF viewer and calculator, or the same familiar digital takeoff tool. Reading printed dimensions and schedules is allowed in both workflows. Use one AI tool throughout. Choose Bobyard if both operators have access, Togal.AI if that is the accessible specialist tool, or one named vision model as a separate classroom comparison. Write down the tool and version where available. If a tool cannot produce an item, leave the first-pass value blank and record any manual work to recover it during review.

## Start a run

1. Use **Setup**, **First pass**, and **Review** as three stopwatch laps. Start setup when the drawing and tasks become available. Include import, locating the right sheet, and scale checks. Use printed dimensions or a graphic scale, since a scan can be resized. Record one-time sign-in or practice outside the timed run.
2. During first pass, produce the six quantities and preserve the initial output or markup. Use decimals for feet and square feet. For AI runs, record which measurements were returned and any active operator work or waiting. If using a vision model, attach only the assigned PDF in a fresh chat, paste that case's task card, and use the same instruction each time: “Return one row per task with task ID, numeric quantity, unit, and drawing location. Leave an unsupported quantity blank and say why.”
3. Review against the drawing using the same checklist for both methods. Check scope, scale, omissions, duplicates, and schedules. Enter corrections and note why each item changed. Stop the clock when the corrected list is ready. Keep your own results hidden from the other operator until all runs are in.
4. Enter each phase in seconds in a copy of [runs.csv](runs.csv) and each quantity and evidence location in [quantities.csv](quantities.csv). Entries for each stage can remain blank if the tool or operator returned no quantity. Enter zero extras and duplicates when there are none. A source location can be a page and room, marked opening, dimension chain, or schedule row. Preserve both stages even if the values match.

## Score after both operators finish

The protocol calls for a separate reference key with drawing locations and calculations. The participant packet contains the drawings, task cards, and blank logs. The class repo also includes a Python scorer. Transfer each operator's completed rows into one copy of each CSV, retaining the given IDs. [Scoring protocol](../paired-trial.md#results-to-collect)

Counts must match exactly. Lengths and areas use an illustrative ±5% tolerance. To pass a run, all six final quantities must meet their rule and there must be no extra or duplicate line items. Compare total time on each drawing when both runs pass. Review changes, source traceability, and incomplete runs are also recorded. R4-A1 checks whether a quantity can be traced to both floor plans and the appropriate schedule row, following the source-grounding idea from the [preconstruction interviews](../../research-gaps.md#upstream-practitioner-context).

## Drawing sources

These scans document existing buildings. The four included PDFs extract the indicated pages from the Historic American Buildings Survey records without changing drawing content. The Library of Congress describes original survey drawings made for the U.S. government as public domain and flags occasional third-party material in the collection. Cite the survey and original page for each case. This sample consists of historic residential surveys. [Library of Congress rights guidance](https://www.loc.gov/rr/print/res/114_habs.html)

| Case | Survey | Original PDF page |
| --- | --- | --- |
| R1 | Matsell Cottage, HABS IL-1184 | [p. 14, printed p. 13](https://tile.loc.gov/storage-services/master/pnp/habshaer/il/il0700/il0717/data/il0717data.pdf#page=14) |
| R2 | 182 Zane Street, HABS WV-275 | [p. 3](https://tile.loc.gov/storage-services/master/pnp/habshaer/wv/wv0300/wv0365/data/wv0365cap.pdf#page=3) |
| R3 | 19 Winters Lane, HABS MD-1050 | [p. 5, printed p. 4](https://tile.loc.gov/storage-services/master/pnp/habshaer/md/md1200/md1278/data/md1278data.pdf#page=5) |
| R4 | Kanawha River Lock and Dam No. 11, Lockmaster’s House, HABS WV-287-B | [pp. 12–13, printed pp. 11–12](https://tile.loc.gov/storage-services/master/pnp/habshaer/wv/wv0400/wv0434/data/wv0434data.pdf#page=12) |
