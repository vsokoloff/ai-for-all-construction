# Quantity takeoff benchmark

This optional demo was built while exploring possible classroom exercises. The class report and presentation use published takeoff research, vendor materials, and practitioner interviews. This demo had one generic vision-model pilot on synthetic drawings.

The [proposed paired trial](paired-trial.md) uses the same drawing for both methods and collects time through review. The original synthetic exercise below provides practice and pilot records.

[Open the prepared real-drawing trial](real-drawings/README.md) for the four Library of Congress cases and the round assignments.

Use the four scored floor plans to compare one manual workflow and one AI-assisted workflow at each of two difficulty levels. The sheet generator derives the reference counts, lengths, and areas from the exact geometry. The PDF scale bar represents 5 metres. The drawings are synthetic classroom fixtures.

## Run the four trials

1. Confirm you can open [the practice sheet](sheets/P.pdf) with your takeoff tool. Use [the offline measuring page](measure.html) for manual lengths and areas if you need a measuring tool. Open the HTML file from the extracted folder so it can find the drawing images. Calibrate with the two endpoints of the 5 m scale bar. Count the symbols by eye.
2. Copy the [observations template](observations-template.csv) to `observations.csv` and the [timing template](times-template.csv) to `times.csv`. Use the task labels in the table below. Keep the key, prior pilot results, and generator closed during the test.
3. Run [S1](sheets/S1.pdf) manually, [S2](sheets/S2.pdf) assisted, [C1](sheets/C1.pdf) assisted, and [C2](sheets/C2.pdf) manually, in that order. Use Bobyard if available, or Togal.AI. Once you choose an assisted tool, use the same tool on both drawings. If both specialist tools are unavailable, give images of the two assisted sheets to your chosen vision model in fresh chats with the same prompt and no key.
4. Time setup from opening the sheet through scale and tool preparation. Time the first pass through recording the six initial values, including waiting for AI output when applicable. Save that raw output. Time the review separately through measuring any missed quantities, correcting any detected errors from the drawing, and recording the six final values. Use blank cells for missing quantities, and use zero only for a measured quantity or a timing phase that genuinely took zero seconds.
5. Once all outputs are saved, run the scorer from the benchmark folder. The script uses Python's standard library.

```sh
python3 score.py observations.csv --times times.csv --output scored.json
```

| Task | Measurement | Unit |
| --- | --- | --- |
| D | Door symbols on the bottom exterior wall | count |
| W | Window symbols on the top exterior wall | count |
| L1 | End-to-end centerline of the solid blue path, including bends | m |
| L2 | End-to-end centerline of the dashed orange path, including bends | m |
| A1 | Full shaded polygon labeled A1 | m² |
| A2 | Full shaded polygon labeled A2 | m² |

Counts require exact agreement. Lengths and areas permit at most 5% absolute error. For a timed stage with all values blank the output records six missing values. A stage with no elapsed time and no recorded values appears as unrun. A sheet passes the final stage when all six quantities pass. The scorer calculates time savings only when both sheets in a matched pair pass the final stage and both have complete timing. Signed error is positive above the reference and negative below it.

## Completed pilot

One GPT-6.1 Terra invocation received the rendered S2 and C1 drawing images and the six quantity definitions. It was asked to interpret the drawings visually without using measurement software or the answer key. It returned all 12 quantities exactly. The pilot used one invocation for both sheets and collected first-pass quantities only. Elapsed time, human review and a manual baseline remain open. Running Bobyard or Togal.AI requires a signed-in account.

- [Raw model response](pilot/model-response.json)
- [Scorer input](pilot/observations.csv)
- [Scorer output](pilot/scored.json)

To rebuild the PDFs and key, run `python3 make_sheets.py` in an environment with ReportLab installed. The measuring page uses 144 dpi PNGs of the bundled PDFs. Re-render the PNGs if you change the geometry and use fresh sheets for subsequent scored trials.
