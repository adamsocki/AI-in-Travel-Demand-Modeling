# Contributing

Thank you so much for helping keep this list useful. There are two kinds of contribution:

- **Add or correct a paper** in the [paper index](papers/README.md).
- **Write or update a synthesis note** in [synthesis/](synthesis/).

Open a pull request with your change. 

## Contents
- [What belongs here](#what-belongs-here)
- [Adding a paper](#adding-a-paper)
  - [Verify the source](#verify-the-source)
  - [Preprints and published versions](#preprints-and-published-versions)
  - [Paper entry template](#paper-entry-template)
  - [Citation style](#citation-style)
  - [Link a new paper to synthesis notes](#link-a-new-paper-to-synthesis-notes)
- [Writing a synthesis note](#writing-a-synthesis-note)
  - [Synthesis note template](#synthesis-note-template)
- [Before you open a pull request](#before-you-open-a-pull-request)

## What belongs here

This repository is for practitioners who build and apply travel demand models. A paper belongs here if it uses AI, machine learning or large language models to **estimate, forecast, simulate or explain travel demand**, or to help modelers build and run demand models.

Papers are filed by **stage of the modeling workflow**, not by AI method. The method goes in the `Method:` tag. Studies with no AI or ML component are out of scope.

Each paper has **one home category**: the one that best matches its main contribution. If it also fits elsewhere, add a one-line cross-reference in the other category rather than a second full entry.

When the choice is unclear, use these rules:
- **Virtual respondents (LLM-simulated travelers):** use *Activity, Trip, and Tour Simulation* if they generate complete travel patterns, and *Travel Choice Modeling* if they answer a specific choice experiment.
- **Calibration vs. forecasting:** use *Model Development, Calibration, and Validation* if the goal is to build, tune or check a model, and *Model Integration, Forecasting, and Scenario Analysis* if the goal is to produce forecasts or test scenarios. This applies to ML emulators too.
- **Reviews, benchmarks and datasets** always go in *Reviews, Benchmarks, and Datasets*, even if they focus on one stage.
- **Emerging mobility and behavior change** (AVs, MaaS, micromobility, telework, post-pandemic shifts) is not a category. File the paper by its workflow stage and add a `Topic:` tag.
- **Short-term operational forecasting** is in scope only if it feeds planning or demand models. File it under *Model Integration, Forecasting, and Scenario Analysis*.

## Adding a paper

1. Find the right category page in [papers/](papers/README.md).
2. Put the entry under the best `###` subtopic. Add a new subtopic if none fits.
3. Within a subtopic, list papers **newest first**.
4. Fill in every field of the [paper entry template](#paper-entry-template).

### Verify the source

Every entry must be checked against the paper itself. Do not add a paper from a citation list, a search summary or an AI tool's output without opening it.

- [ ] The title link resolves to the paper (use the DOI where one exists).
- [ ] Title, authors, venue and year match the paper.
- [ ] **Citation** is in APA 7 style and its details match the paper. Update it when a preprint is published.
- [ ] You have read at least the abstract, methods and results.
- [ ] **Approach** and **Evidence** describe what the authors actually did and found, paraphrased in your own words.
- [ ] Any numbers you quote appear in the paper.
- [ ] Your own view stays in **Takeaway for practice**.

### Preprints and published versions

- Keep **one entry per paper**, even if it exists as both a preprint and a published version.
- Use the **published version** for the title, venue and citation. For *Published + preprint*, add a link to the preprint after the status, for example `Published + preprint ([arXiv](https://arxiv.org/abs/...))`.
- Set **Status** to:
  - *Published*: only the published version is available.
  - *Preprint*: not yet published.
  - *Published + preprint*: both exist, and the preprint is freely available.
- When a preprint is published, update the existing entry rather than adding a new one. If the methods or results changed between versions, summarize the published version and add a note.

### Paper entry template

Copy this into the right category page:

```markdown
#### [Paper title](https://doi.org/...) (First author et al., Year)
- **Status:** Published | Preprint | Published + preprint ([arXiv](https://arxiv.org/abs/...))
- **Citation:** Full citation in APA 7 style (see [Citation style](#citation-style)).
- **Approach:** What the authors did: data, method, and setting. 2–3 sentences.
- **Evidence:** What they found, with key results. 1–3 sentences.
- **Takeaway for practice:** What a modeler could reuse, and any caveats. 1–3 sentences.
- **Tags:** `Method: ...` `Data: ...` `Region: ...` `Topic: ...`
- **Synthesis notes:** [Note title](../synthesis/note-file.md), or *None yet*
```

### Citation style

Use **APA 7** for every citation, but leave out the DOI or URL at the end. The paper title in the entry heading links to the paper instead (use the DOI link where one exists).

- **Journal article:** Author, A. A., Author, B. B., & Author, C. C. (Year). Title of article in sentence case. *Journal Name in Title Case*, *Volume*(Issue), pages.
- **Conference paper:** Author, A. A., & Author, B. B. (Year). Title of paper in sentence case. In *Proceedings Title* (pp. pages). Publisher.
- **Preprint:** Author, A. A., & Author, B. B. (Year). *Title of preprint in sentence case* [Preprint]. Server name.
- **Report:** Author, A. A., or Organization. (Year). *Title of report in sentence case* (Report No. xxx). Publisher.

Notes:
- Use sentence case for titles: capitalize only the first word, the first word after a colon, proper nouns and acronyms (for example LLM, GPS, ActivitySim).
- List up to 20 authors. For 21 or more, list the first 19, then "...", then the last author.
- Many publisher pages offer an APA option under "Cite this article". Check it against these rules, because publisher formatting is not always correct.

Tag guidance:
- A `Method:` tag is **required** on every entry (for example `Method: LLM`, `Method: GNN`, `Method: VAE`, `Method: Random forest`). Use more than one if needed.
- `Data:`, `Region:` and `Topic:` tags are optional (for example `Data: GPS`, `Data: Smart card`, `Region: US`, `Topic: AVs`, `Topic: Telework`).
- Reuse existing tags before inventing new ones.

### Link a new paper to synthesis notes

If the paper is relevant to an existing synthesis note:

1. Add the paper to that note's **Papers drawn on** list.
2. Update the note's text if the paper changes or adds to its answer, and update **Last reviewed**.
3. Add the note to the paper entry's **Synthesis notes** field.

Links should go both ways, so readers can move from a paper to the notes that use it and back.

## Writing a synthesis note

A synthesis note answers one **practical question** a modeler might ask, drawing on several papers in the index. For example: *"Can an ML model replace the mode choice step in an existing ABM?"*

- Draw on **at least two papers** from the index. Add any missing papers to the index first.
- Be clear about which statements come from papers and which are your own judgment.
- Name the file after the question, for example `synthesis/ml-mode-choice-in-abms.md`.

### Synthesis note template

```markdown
# Question in plain language?

**Last reviewed:** YYYY-MM-DD

## Short answer
2–4 sentences a busy modeler can act on.

## Papers drawn on
- [Paper title (Author et al., Year)](../papers/04-travel-choice-modeling.md#paper-title-author-et-al-year)
- ...

## What the evidence says
How the papers fit together, where they agree, and where they disagree.

## Where it fits in a modeling workflow
Which model step, what data it needs, and what it would replace or add.

## Gaps and risks
What has not been shown yet, transferability concerns, and data or validation needs.
```

## Before you open a pull request

- [ ] The source is verified (see [Verify the source](#verify-the-source)).
- [ ] The entry uses the template and sits in the right category and subtopic.
- [ ] The paper is not already listed. Search the repository for its title.
- [ ] Links work, including links between papers and synthesis notes.
- [ ] New subtopics are added to that category page's headings.
- [ ] One paper or one synthesis note per pull request, where practical.

By contributing, you agree that your contribution is released under the repository's [CC0 1.0 license](LICENSE).
