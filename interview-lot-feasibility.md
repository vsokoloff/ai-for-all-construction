# Lot feasibility and early design interview

Source: meeting notes supplied by Veronica Sokoloff Cortes. The meeting date was absent from the supplied notes, and the linked transcript was inaccessible during retrieval. [Granola meeting](https://notes.granola.ai/t/adad8f9c-7395-44fd-8016-fb1eaff28dc7)

## Context

Veronica met Juan Carlos Gallego Patiño while working with Guillermo Umaña Ramirez on AI for supply chain. An earlier conversation with Francisco Vermont in procurement had suggested looking upstream at budgeting and design as well as materials logistics.

## Rendering and supplier catalogs

Juan Carlos described using PromeAI for rendering and reported time and cost savings relative to a workflow that used Revit and an external render artist. The team discussed making renders reference real products, such as 60 × 60 cm Cerámica Italia porcelain tile. Guillermo suggested collecting current supplier catalog data for categories such as ceramics and PVC. The notes give no measured rendering time or cost. [PromeAI architecture rendering](https://www.promeai.pro/architecture-sketch-transformation)

## Lot constraints and cabidas

The manual work of assembling a lot's planning, environmental, and cadastral constraints, or *determinantes*, was described as 8–10 hours or one to two days. Sources include the municipal land-use plan (POT), environmental portals, and Agustín Codazzi cadastral records. Juan Carlos said a vendor already in the team's software package reduced the lookup to about 20 minutes. Francisco González was to verify which vendor it was. The notes give no benchmark protocol for the timing.

Juan Carlos identified a remaining problem for the team. Given the lot boundary, setbacks, waterway easements, floor area ratio (*índice de construcción*), lot coverage, and parking requirements, they wanted schematic 3D building configurations showing how many units could fit at sizes such as 55, 70, and 90 m². The objective was to maximize sellable area while respecting the applicable constraints. He referenced a New York City planning tool video as a possible example. Generating those options was a desired capability, separate from the reported timing for gathering constraints.

## Market absorption

Juan Carlos described Galería Inmobiliaria as the trusted source for monthly sales by product type and area. He found it quick to check manually and saw little immediate need to automate it. Guillermo said the data was already in the PlateTale data lake and could be useful later.

## Follow-up recorded in the interview

- Guillermo would contact Francisco González, Gerente de Estructuración Centro, to set up a session with the lot-analysis vendor. Juan Carlos approved the outreach.
- Veronica would look for the New York City planning-tool video and explore how PromeAI, Chrome AI, and tools for generating cabidas could complement the team's existing workflow.
