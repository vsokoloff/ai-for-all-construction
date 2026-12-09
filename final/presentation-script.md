# Presentation script: AI takeoff findings

Eight-minute talk for [takeoff-findings-presentation.pptx](takeoff-findings-presentation.pptx). The same text is in each slide's speaker notes. Timings assume about 130 spoken words per minute.

## Samih Sawiris — slides 1–3 (about 2.6 min)

### Slide 1: Title

Good afternoon. I'm Samih Sawiris, and together with Felix Vogel and Veronica Sokoloff Cortes I'll walk you through what the evidence actually shows about AI quantity takeoff in construction. Our short answer: AI can save real time on some takeoff tasks, even after an estimator checks the result. But the errors it leaves behind are not random. They tend to lean in one direction, and that matters when money is on the line.

### Slide 2: Why takeoff matters

First, what is a takeoff? Before a contractor can bid on a building, someone has to go through the 2D drawings and count the doors and fixtures, measure runs of duct or conduit, and calculate the areas of floors, ceilings and walls. Estimators then add prices and labor to those quantities to build the bid. On a big project this is slow, skilled work. Tools like Togal.AI and Bobyard promise to do the measuring in minutes. But a fast first pass only helps if the time spent checking it and fixing its mistakes doesn't eat the savings. So we asked two questions. One: how much time do AI workflows save when the clock includes the estimator's checks and corrections? Two: how well do the AI quantities agree with a reference takeoff, and does that differ for counts, lengths and areas?

### Slide 3: How we studied it

We answered these by combining three kinds of evidence and comparing them on the same measures. First, published studies: two timed comparisons of Togal.AI against manual takeoff software, and a project called Thurston Hall at Utica University, where researchers published 29 pairs of quantities from Togal and from the contractor. We recalculated how far apart each pair was. Second, vendor claims from Togal and Bobyard, which we read closely for what their clocks actually include. Third, interviews: with Orascom Construction about its planned Bobyard pilot, and with practitioners working on lot feasibility. Throughout, we kept the time to the first AI output separate from the time after a person has checked it. Felix will now walk you through what we found.

*Hand off to Felix.*

## Felix Vogel — slides 4–6 (about 2.6 min)

### Slide 4: Time saved after review

Thanks, Samih. Let's start with time. In the clearest study, one first-time operator measured two fire-station plans with both tools. Togal produced its first quantities in just 1.2 minutes, but the full job, including adjustments, took 37 minutes. The same work in On-Screen Takeoff took 155 minutes. Most of those 37 minutes came after the first output. Even with adjustments, the operator saved 118 minutes. A classroom study with 60 students found a similar pattern: 38.78 minutes with Togal versus 79.70 with Bluebeam, and even the checking step was faster. Bobyard advertises 50 to 90 percent savings, and one landscaping customer reported going from four to six hours down to 20 to 30 minutes. But those are vendor-reported figures, and they don't say how much time went into correcting the output.

### Slide 5: Agreement depends on what you measure

Now accuracy. Using an illustrative 5 percent cutoff on the 29 Thurston Hall items, the picture depends on what you measure. Counts did well: 11 of 13 were within 5 percent, and all 10 window types matched exactly, though one door count was 10 against the contractor's 6. Areas were mixed: 9 of 15 were within 5 percent. And the single length item, base finish, was the outlier: Togal measured about 2,700 feet against the contractor's 12,978, a 79 percent shortfall.

### Slide 6: Area errors lean low

The more important finding is the direction of the errors. Twelve of the 15 area quantities came in below the contractor's. Every ceiling finish and every floor finish was low. Ceilings were the weakest: only 1 of 5 was within 5 percent, compared with 4 of 5 for floors and 4 of 5 for exterior finishes. If each item were independent and equally likely to be high or low, the chance of at least 12 of 15 going in either direction would be about 3.5 percent. That’s an exploratory two-sided exact sign test. Items from one building can share errors. Why does direction matter? If a bid uses fixed unit prices, a quantity that is too low makes that bid line too low. A contractor who wins the job could end up with less money budgeted than the work needs. Vica will take us through what practitioners told us.

*Hand off to Vica.*

## Veronica (Vica) Sokoloff Cortes — slides 7–9 (about 2.4 min)

### Slide 7: What practitioners told us

Thanks, Felix. Practitioners help explain why this matters. Orascom Construction told us that surveying quantities uses roughly 30 percent of its pricing labor, and on a fully designed project of 500 to 1,000 drawings it can take about eight weeks, even in a favorable case. Today its estimators check about 10 percent of a takeoff that a third party produces. For its planned Bobyard pilot, the target is 98 percent accuracy within 48 hours. That pilot hasn't reported results yet. Coastal Construction reported 98 percent accuracy with Togal and close to a million dollars in first-year savings, but neither company defines how accuracy is measured. From our conversations about lot feasibility we took one practical idea: every AI quantity should trace back to the plan, schedule or dimension it came from, so a reviewer can check it quickly.

### Slide 8: Limits of the evidence

We want to be clear about the limits. The timed studies cover selected tasks, with a first-time operator or students rather than professional estimators. Thurston Hall is one building, with only one length item and no record of how long each item took to review. Vendor stories rarely say when the clock stopped. And we couldn't separate how much of the gain comes from the AI model itself versus the workflow around it, or what the software costs.

### Slide 9: Conclusion and next steps

So what do we conclude? AI-assisted takeoff can save substantial time on bounded tasks, even after a person checks it. On this building, ceilings tended to come in low, and base finish, the only length item, was 79 percent short. An estimator would want to check those quantities before bidding. Next, we'd run a field trial where professional estimators use both workflows on the same drawings, against an independently checked reference, tracking review time and the direction of errors. We'd also test whether a smaller model fine-tuned on estimator corrections can match a frontier model, comparing the cost of each takeoff that passes review. Thank you. We're happy to take questions.
