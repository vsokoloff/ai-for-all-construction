# Proposed manual vs. AI-assisted takeoff trial

**Question.** On the same 2D construction drawings, does a specialist AI tool reduce total takeoff time through review while producing quantities that meet the same accuracy rules?

[Open the prepared participant packet](real-drawings/README.md) for the four drawing sets and assigned runs.

## Drawings and tools

- Use four fresh drawing sets, two straightforward and two more demanding. A set can be one floor plan plus a schedule or detail if the task needs it. Use real drawings the team is allowed to process if possible. Choose bounded architectural quantities, such as two door or fixture counts, two wall runs, and two finish areas per set. State the scope, units, scale, and measurement rules in advance, including how to treat openings and which wall length to measure.
- For the more demanding sets, favor cluttered annotations, irregular boundaries, or a count that needs reconciliation with a schedule. Record which feature differs. Provide both methods the same drawing package, revision, and task list.
- Use one specialist tool in every AI run. Bobyard would directly address the Orascom gap if the team can use it. Togal.AI is the alternative. Use a familiar digital count and measurement tool for the manual runs. If neither specialist tool is available, use one named vision model and describe the findings as a vision-model trial. Record the tool, version if available, operator experience, supported tasks, and any fallback to manual work.
- Use the existing [synthetic benchmark](README.md) as a practice round. If real drawings are unavailable, repeat the paired design on new synthetic plans with known geometry. Keep the [previous synthetic pilot](README.md#completed-pilot) outside the new evaluation.

## Assignment and procedure

One team member prepares and verifies the reference quantities with source-sheet locations. Cross-check a scheduled item against the plan and independently remeasure the lengths and areas or use model-derived geometry where available. Resolve ambiguities before the runs. Keep the reference, earlier outputs, and scores hidden from both operators. Give each operator a practice run with both tools on a different sheet.

The other two team members work independently. Each sees each scored drawing once and runs each method twice. Both methods are applied to every drawing, by different people.

| Round | Drawing | Operator A | Operator B |
| --- | --- | --- | --- |
| 1 | Straightforward 1 | Manual | AI-assisted |
| 2 | More demanding 1 | AI-assisted | Manual |
| 3 | Straightforward 2 | AI-assisted | Manual |
| 4 | More demanding 2 | Manual | AI-assisted |

For each run:

1. **Setup.** Start timing with the drawing package and task list available. Include import and scale calibration. Keep account creation and training separate as one-time costs.
2. **First pass.** Save the initial list and any marked-up source locations before making corrections. Include automated processing in elapsed time. Log any unavailable quantity as missing and record any manual fallback.
3. **Review and corrections.** Have each operator use the same checklist on their own output. Check scale, scope, duplicates, omissions, and the source of each quantity. Save the corrected list and log what changed. Stop timing when the operator submits the reviewed list. Record active labor and elapsed time separately if the tool processes while the operator waits.
4. **Scoring.** After the runs, the third team member compares both stages with the reference using neutral run labels. Scoring time is part of the experiment. Any review required in the operator's takeoff workflow is part of the measured run.

## Results to collect

- **Time.** Report setup, first pass, review and total minutes for each drawing and method. Calculate paired time saved as manual total minus AI-assisted total when both pass the same final quality rule. Show every run and indicate failures next to its time. Summarize paired differences with the median and range.
- **Completeness.** Report how many expected line items were returned out of all expected items. Log missing, extra, and duplicate items separately. A correct subtotal can still include wrong or duplicate objects, so save locations when the tool makes them available.
- **Quantity error.** Show exact count agreement and absolute and signed errors for length and area, with an illustrative 5% tolerance for continuous measures. Count missing items as failures in the pass rate. For a reference of zero, report the absolute discrepancy in the original unit. Avoid percentage division by zero. A drawing passes if all required counts are exact, all required continuous measurements meet tolerance, and there are no extras or duplicates. Keep units separate.
- **Effect of review.** Show how many errors were fixed, introduced, or remained, and how many minutes review took. Record common causes such as scale confusion, missed symbols, irregular outlines, or double counting across sheets.

Four drawings and two student operators can give a small paired comparison. Use per-drawing results to describe what happened. The Orascom pilot can independently inform professional adoption if the client shares its scoring definition, matched manual and assisted times, and review scope. Claims about whole-project cost, regional drawing conventions, or professional adoption require additional evidence.
