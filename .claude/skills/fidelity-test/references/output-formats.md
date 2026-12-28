# Output formats

The review appears in two places with the same content:

- **In the chat**, the diagram and summaries are a visual made from `assets/review-visual.html`.
- **In `review.md`**, they are Mermaid, which works in other tools and which the checker can read. The rest of this file covers that version.

`review.md` holds the three outputs. The diagram and the written brief are combined: slides on the left, each slide's one-sentence summary to its right, and the gaps listed below. Use these exact headings, because `scripts/check_outputs.py` looks for them.

````markdown
# Fidelity review: <deck title>

## Simple diagram and written brief

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 420}}}%%
flowchart TD
  subgraph A["The problem"]
    S1["<b>How to Cut Support Costs This Year</b><br/>One small request, and why now is the time"]
    N1["It tells people up front that the request is small, so they listen for the reasons."]
    S2["<b>The problem</b><br/>Why the support team is falling behind"]
    N2["It asks people to look at the problem before they judge the solution."]
    S3["<b>Support tickets doubled this year</b><br/>Our team is the same size as last year"]
    N3["The audience may not know how far the team is stretched, so they need to feel the problem first."]
    S4["<b>⚠ Most tickets are repeat questions</b><br/>Five topics make up most of the growth"]
    N4["People may think hiring is the only fix, so they need to see that most tickets are preventable."]
  end
  subgraph B["The ask"]
    S5["<b>The ask</b><br/>What we need, and what it would save"]
    N5["It tells people a decision is coming, so they get ready to make one."]
    S6["<b>Fund a one-quarter help center</b><br/>We need one writer for one quarter"]
    N6["Without a clear request, people could agree with everything and still decide nothing."]
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6
  N1 ~~~ N2 ~~~ N3 ~~~ N4 ~~~ N5 ~~~ N6
  classDef note fill:none,stroke:none,text-align:left
  class N1,N2,N3,N4,N5,N6 note
  classDef gap stroke:#b45309,stroke-width:3px,stroke-dasharray:6 4
  class S4 gap
```

### Gaps to fill

- **Slide 4** ⚠ Needs data: the 60% share is an estimate; export the ticket tags to confirm it.

## Tribal affiliation summary

### Frugality
The ask is one person for one quarter, and slide 6 puts the cost beside the support hours it would save. Slide 3 leads with flat headcount, so the audience sees restraint before it sees a request.
````

## Simple diagram (left column)

- One node per slide, with ids `S1`, `S2` and so on in slide order. Include the cover and closing slides.
- Each node is `S1["<b>Slide title</b><br/>slide description"]`. Copy both word for word from the slide, however long they are. The person reads the summary beside the deck, so matching words let them find each slide at a glance.
- If a title or description reads badly in the diagram, change it on the slide first, then copy it here.
- Put every node in a subgraph named after its section. The first node in each subgraph is that section's intro slide, and its title is the section's name. In the first subgraph the cover comes before it.
- Connect the slides in order with `-->`.
- For a slide with a gap, start the title with `⚠ ` and add the node to the `gap` class. The symbol keeps the gap visible without color.
- Write `#quot;` for a double quote inside a label, because a plain one breaks the diagram.

## Written brief (right column)

- One summary per slide, one sentence each. It answers one question: **"Why does this slide need to exist in order to persuade our audience?"**
- Think about what the audience would doubt, misunderstand or fail to decide if the slide were missing, and say that. "People may think hiring is the only fix, so they need to see that most tickets are preventable" answers the question. "Shows the top five ticket topics" doesn't.
- Use short, plain sentences, because the person reads them all in a row. Don't repeat the title or description.
- If you can't answer the question for a slide, the deck may not need it. Tell the person instead of inventing a reason.
- Each summary is a node with the slide's number, `N1` for `S1`, written on the line after its slide.
- Join all the summaries in order with the invisible link `~~~`. This is what lines each one up beside its slide, so don't connect a summary to its slide: that would push it onto the next row.
- Keep the first line, which sets the text width, and the `note` class, which removes the boxes around the summaries.

## Gaps to fill

- One line per gap: `- **Slide 2** ⚠ Needs data: ...` or `- **Slide 2** ⚠ Needs guidance: ...`.
- Link each one to its slide when the deck has a web address: `- **[Slide 2](<deck link>#slide-2)** ⚠ Needs data: ...`. In a file with no address, the slide number is enough.
  - **Needs data**: a fact, number, source or example is missing or weak.
  - **Needs guidance**: only the person can decide, such as a choice between two positions.
- Make each gap specific enough to act on: what is missing, and what would fix it.
- List real gaps only. If every slide is flagged, none stands out.
- An unknown from question 2 that the deck doesn't resolve must be a gap on the slide it affects most. If the slide has a "To add" box, describe the same missing piece here.

## Tribal affiliation summary

- One `###` heading per value, in the person's own words.
- One paragraph at most, about 40 to 90 words.
- Name the slides and the choices made: what leads, what evidence was used, what was cut. "The tone is confident throughout" can't be checked; "slide 4 gives the rollback plan before the launch date" can.
- If a value barely shaped the deck, or pulled against another one, say so. The person needs to know that more than they need a tidy answer.
