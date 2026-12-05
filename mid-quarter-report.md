# Mid-quarter report

[Original Google Doc](https://docs.google.com/document/d/1bqa-yf1yvM1pfWrMDp3_nZuBSUWvgZju4VIRTbpaSts)

## Revised Mid-Quarter Report

AI and cost savings in construction

Mid-quarter report | Veronica Sokoloff Cortes, Samih Sawiris, Felix Vogel

Overview

We decided to narrow down our project to measure how AI tools for construction can reduce the number of days takeoff takes for a project. We are looking at the dispensaries between what academic papers, marketing teams, and real users think. After we have a good understanding of where these three sources seem to align we believe we will have a better understanding of how these tools are actually beneficial in practice. To which we hope to add implications to then tie to the rest of the construction industry.

What we have found

There are many different workflows in construction that could be automated, one of which is takeoff. Takeoff is defined as “the process of measuring, counting, and listing all materials and quantities needed to complete a building project based on architectural blueprints and plans.” (Gemini) Interestingly, this is one of those processes that requires a lot of data and predictions/intelligence. With the commercialization of AI optimization tools this was an area in which AI seemed to be perfect to help. We found two tools that automate takeoff: Bobyard and Togal.ai.

Togal.AI

We read a study that reported that 75% less time was spent on takeoff when using togal.ai. This study was advertised on the togal.ai case studies, so there is a risk of bias. While the study was conducted by a third party, it is one study that they chose to highlight to further sell their product. Nonetheless, this is proof that it reduced the time of takeoff at least in one place. (https://www.togal.ai/case-study/ku-study-togal-vs-ost) This gave us a good number to further investigate, but it does not mean that AI reduces the cost/time of the entire production by around 70%. There is still a need to understand if there is a human in the loop needed for these tools to fully work, and if the results actually hold true for all users across all different projects.

Leading to this finding we found an academic paper that found that the tool is good for time-savings, but right now isn't ready to work completely on its own. This study found specifically that togal is very good at counting individual items, like doors and windows, and measuring simple spaces. They “found Togal AI’s overall deviations were small but statistically significant, showing a consistent underestimation for area-based quantities while achieving near-perfect alignment for count-based items." (paper)

The limitation we observed seems to be be common across current AI estimation tools as opposed to being a software specific issue. A study led by Abdelsalam et al. (2026) analyzed an AI strategy consisting of combining Building Information Modeling (BIM) with LLMs. Under this system, estimation time dropped 98.6% (from hours to 42.3 seconds) while also having perfect semantic database matching. Compared with Togal AI findings, Abdelsalam’s system produced an underestimation (-5.1% variance) and when looking at more complex spaces (such as linear conduits) there are also extraction discrepancies. Our biggest takeaway from looking at these studies is that there are AI tools that can drastically accelerate the repetitive aspects of cost estimation.

But it seems that right now there is still an inability for these tools to independently process harder architectural geometries dictates that human estimators are still very much essential for final quality control.

We are still to ask real users and get a first hand experience of what it really feels like to use these tools. That interview is scheduled for the upcoming days.

Broader AI Implementations and Physical Bottlenecks

We also looked at other AI tools: Wrike and Smartsheet, but we found these tools are there to help with managing operational work [5] and will not serve as a good way of comparing. It would be like comparing  apples and cats–very difficult as they are not tools for the same processes. Therefore, we decided  to stick to Bobyard and Togal.AI which are automating similar workflows and would be better tools to compare.

Nonetheless we still learned a lot of relevant information to how AI can improve construction, we read a few papers to explore broader uses of generative AI in construction. Taiwo et al. (2024) [3] notes that RAG improves the quality, relevance and reproducibility of answers regarding construction contracts by 9.4%, 5.2%, and 4.8%, respectively. This type of improvement is very important, because it reduces time spent finding information and will usually enable more informed decision making but this by no means guarantees actual time was saved. RAG systems are very interesting in general and we agree more companies in construction should build a good RAG system to better use their company knowledge to make more informed decisions and especially if they are using AI the AI should be able to see this well. Nonetheless this is not something that is very easy to measure so we decided not to go too much into depth.

Given the novelty of these technologies, there is not a lot of proof of how well they work, especially because each construction project has a longer life span than other industries, therefore these tools have only been tested in a few real sites. ACM Computing Surveys review by Sherkat and colleagues (2025) [10] says many symbolic AI construction planning systems have not yet been tested enough on real sites. This is something that we keep in mind when evaluating how good these tools are. But this also makes us more lenient and excited to understand how the human is interacting with the tools and feeling the benefits. This first hand experience may be a lot more indicative of the effectiveness of these tools than the results in reduced time per project.

https://doi.org/10.1145/3729529

Challenges and next steps

After getting feedback, we decided to look at three different source types: academic papers (in progress), marketing claims from companies selling these products (in progress), and user feedback both in interviews and company reports. We’re going to look at takeoffs and estimating tools for construction. This will include the time it takes to check and fix the results, not just the first pass. For each source, we will first record what was tested, then the extent of human involvement, and finally the source of the information (academic study v company v individual’s experience). Right now takeoffs look to be a good workflow to look into since time is quantifiable. We aren't sure yet of which workflow to prioritise however. We’re still actively seeking out more academic papers and haven't yet done the interview. One thing to note is that saving time doesn't necessarily equate to saving money. Issues like software costs, time taken to set up, labor costs and whether hours saved actually convert into productive hours also have to be considered.

We plan to find more research papers and then may compare the academic claims with marketing claims (probably displayed on a table). We have also contacted someone that will be giving us insight into how it's like using Bobyard. We are also looking to find construction company case studies/blogs that can serve us as first evidence of how these tools are used in practice.

The next steps for our group are:

- Split up what is left in terms of literature

- Gather marketing statistics from vendors

- Conduct our interview and compare claims

References

[1] Victoria & Brian (2026). Togal.AI versus On-Screen Takeoff. ASCE, pp. 889-899.

[2] Ghimire et al. (2023). Generative AI in the Construction Industry: Opportunities & Challenges.

[3] Taiwo et al. (2024). Generative AI in the Construction Industry: A State-of-the-art Analysis.

[4] JLL (2026). 2026 Global Data Center Outlook.

[5] Product information: Bobyard; Togal.AI; Wrike; Smartsheet

Two additional papers may help us compare the tools. Valinejadshoubi et al. [11] is a study of automated takeoffs using BIM, which could be interesting for accuracy measurements although different from 2D drawing takeoffs which we focus on. Jamieson et al. [12] is a study detecting symbols in construction diagrams, which will help explain where automations work and where manual checks are needed.

[6] Abdelsalam, Ashmawi, and Nguyen (2026). BIM-based electrical system cost estimation. Buildings. https://doi.org/10.3390/buildings16030485

[7] Autodesk (2023). Increase Your Estimating Productivity by 25% with Autodesk Takeoff. https://www.autodesk.com/autodesk-university/class/Increase-Your-Estimating-Productivity-by-25-with-Autodesk-Takeoff-2023

[8] Autodesk. Windover Construction Autodesk Takeoff case study. https://construction.autodesk.com/resources/general-contractors-customer-stories/windover-construction-autodesk-takeoff

[9] Autodesk. IMC Construction quantity takeoff case study. https://construction.autodesk.com/resources/customers/how-imc-construction-reduced-quantity-takeoff-time-by-40-percent/

[10] Sherkat et al. (2025). Review of symbolic AI planning in construction. ACM Computing Surveys. https://doi.org/10.1145/3729529

[11] Valinejadshoubi et al. (2024). Automated System for High-Accuracy Quantity Takeoff Using BIM. https://doi.org/10.1016/j.autcon.2023.105155

[12] Jamieson et al. (2025). Towards Fully Automated Processing and Analysis of Construction Diagrams. https://doi.org/10.1007/s10032-024-00492-9

## Original working tab

Mid-quarter report [Due 11/05, 11:59pm]  A 2 page write up that summarizes current progress up to this point (due date on the lecture schedule), including progress, findings, and any observed obstacles and potential workarounds you are exploring or will explore.

Overview:

Overall we have done mostly a lot of research understanding the AI tools that are out there for construction. We have spend a lot of time understanding who uses them, who the ICP, what it automates, and how many people are actually using them. We have also read a few papers.





Literature:

- They found that AI can reduce time up to about 70% according to https://ascelibrary.org/doi/10.1061/9780784486986.086. This is a good readson to believe that AI can accelerate estimation tasks, but nonetheless it's not proof.

- We also read that adding RAG (retrieval-augmented generation) improved the quality by 5.2%, relevance by 9.4%, and reproducibility by 4.8% when querying construction contracts. https://arxiv.org/abs/2402.09939

- JLL reported that 57% of data center projects had construction delays of at least three months in 2025. This is due to outside factors like estimated time when chips will be ready or when permits and things out of control for a company, this helps explain why reducing planning time alone might not accelerate an entire project and bottle neck may be somewhere else

Comparing tools:

Tool

Users

What it claims to automate

Evidence

Bobyard

Estimators and trade contractors

Counts and measures quantities from drawings

Togle.ai

Estimate of time

Quantity takeoffs from construction plans

wrike

Project managers and construction teams

Task routing, project summaries, workflow management

smartsheet

Project and operations managers

Reporting, data analysis, project setup, workflow automation

- *Bobyard and Togal.AI automate estimating tasks

- *Wrike and Smartsheet mostly improve project management and coordination

Can transformers actually do this

Sources:

https://www.microsoft.com/en-us/copilot/ai-knowledge/ai-in-construction

- Ghimire, P., Kim, K., & Acharya, M. (2023). Generative AI in the Construction Industry: Opportunities & Challenges. https://arxiv.org/abs/2310.04427

- Taiwo, R., et al. (2024). Generative AI in the Construction Industry: A State-of-the-art Analysis. https://arxiv.org/abs/2402.09939

- Victoria, M. S., & Brian, L. (2026). Togal.AI versus On-Screen Takeoff: A Comparative Analysis of Time Efficiency and Accuracy. https://doi.org/10.1061/9780784486986.086

- JLL. (2026). 2026 Global Data Center Outlook. https://www.jll.com/en-ca/insights/market-outlook/global-data-centers

- Product documentation: Bobyard, Wrike, and Smartsheet.
