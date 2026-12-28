---
name: fidelity-test
description: Build a presentation that matches what the person privately wants from it, and return a short private review so they can verify it without reading every slide. Asks three questions first (their personal goal, what is still unknown, three audience values), takes in any extra context, then delivers the deck plus a visual slide map, a written brief with gaps flagged, and a summary of how each audience value shaped the deck. Use this whenever someone asks for a presentation, slide deck, slides, pitch or readout for people at work, or wants to turn a document, PDF or notes into slides, even if they do not say "fidelity test". Also use it when they mention a fidelity test by name.
---

# Fidelity test

People judge their own work on two things they rarely tell an AI: whether they understand the topic well enough (**personal understanding**), and how the audience will receive it (**tribal affiliation**). This skill asks about both, uses the answers to build the deck, then shows how it used them. The person reviews one short page instead of hunting through slides for problems.

## Keep the answers private

The three answers and the review are for the person who asked, and nobody else. People only answer honestly if that holds, so:

- Nothing from the answers or the review goes in the deck: not on slides, in speaker notes, alt text, file names or the deck title. Anyone who opens a deck can read its notes. The one exception is the gaps, which go on a private deck as comments or removable notes (step 8) and come off before it is shared.
- The deck never says why it was framed a certain way. "Because you value speed" on a slide exposes the person. Leading with the timeline does not.
- Everything private lives in `fidelity-output/`, which git ignores (step 1).

## Workflow

### 1. Take in the context

Read everything the person supplied (files, links, pasted notes, earlier conversation) before asking anything. If a source can't be read, say so and ask for it another way rather than guessing at its contents.

Create `fidelity-output/<deck-name>/` in the working directory. If `fidelity-output/.gitignore` doesn't exist, create it containing a single `*`, so nothing in the folder gets committed.

### 2. Ask the three questions, one at a time

Show `assets/questions-form.html`: a small form with one question per screen and an open text box for each. Pass its contents unchanged to an inline widget tool such as `show_widget` (read that tool's guide first if it has one). The person's answers come back as their next message, so end your turn after showing it. Before the form, say in one line that the answers stay private and won't appear in the deck.

The three questions, word for word:

1. What are you personally trying to achieve here? Make it as selfish as possible.
2. What do you still feel is a mystery/is unknown before we start this?
3. What are three values that your audience has which will impact how they view your work? You can be as short as one word for each.

Right after question 2, the form asks **"How do you want to handle what is missing?"** with two choices: "I will fill it in later" or "Help me research it". Two optional questions come last, on other context and on deck style.

**Never suggest answers to the three questions.** No options, examples, placeholders or guesses, in the form or around it. These are the person's own private judgments, and a suggestion would steer them. This rules out multiple-choice tools such as `AskUserQuestion`, which require preset options.

- If there is no widget tool, ask in plain chat, one question per message, waiting for each answer. Ask how to handle what is missing straight after question 2.
- If they named something missing but didn't say how to handle it, ask that before going further. Don't choose for them.
- If the person already answered some of these in their request, remove those `<section class="step">` blocks and ask only the rest. The form renumbers itself.
- If `fidelity-output/style.md` exists, remove the style question, reuse that style, and name it in the line before the form so they can object.
- If they skip a question, continue, and say in the review what that leaves unchecked. Without any answers this is an ordinary deck request, and the review has nothing real to check against.
- If they give more or fewer than three values, use what they gave.

Save the answers in the person's own words to `fidelity-output/<deck-name>/answers.md`.

### 3. Handle what is missing

Saying that something is missing is not a request to go and find it. The person may already have it, know who to ask, or want to choose it themselves. So do no research on their unknowns until they choose.

**"I will fill it in later":** don't look for it. Build the deck with a clearly marked gap where each missing piece belongs (see "Gaps left for the person" in `references/deck-style.md`), and list each one in the review.

**"Help me research it":** start with questions, not a search. They know things you can't look up, and their answers decide what is worth finding.

1. Ask one question per message, open-ended, with no suggested answers. Ask only what would change the search, usually two to four questions, such as:
   - What would this need to show to convince your audience?
   - What have you already found or ruled out?
   - Which people, companies or sources should I start with, or avoid?
2. Say in a line or two what you will look for and where, then do the research. Keep their private answers, employer and project names out of search queries unless they say otherwise.
3. Bring back what you found before it goes in the deck: what each finding shows, its source, and how strong it is, including who published it. Say plainly what you couldn't find.
4. Let them choose what to use. Anything still missing becomes a marked gap, as above.

If they want help with some items and not others, treat each item its own way.

### 4. Plan the story

Use each answer for a different job:

| Answer | What it decides |
|---|---|
| Personal goal | The one thing the audience should think or do at the end, and so what leads, what gets the most room and what is cut |
| Unknowns | Where the gaps go, or which of the findings they chose get used. Each one is either answered with evidence or marked as a gap |
| Audience values | Framing, order, the type of evidence, level of detail and tone |

The goal shapes emphasis, never facts. If the sources don't support what the person wants to claim, make the strongest claim they do support and flag the difference.

Then choose the **anchor visual**: one image or diagram that shows the whole argument and that the deck keeps returning to (see `references/deck-style.md`). Every deck needs one. Choose it before writing slides, because it decides their order. If the deck asks people to try something unproven, a timeline of what has to happen to prove it usually works well.

Check that the deck says why its main question matters before it answers it. The person often leaves this out because it is obvious to them.

Decide the sections, then one takeaway per slide. Start every section with an intro slide that carries the section's name (see "Section intro slides" in `references/deck-style.md`). Two to four sections are usually enough, with at least two content slides in each. Let the material and any time limit set the length; 8 to 12 slides plus the section intros suits most internal decks.

### 5. Build the deck

Read `references/deck-style.md` for the default style, the layouts and how to match a website.

- If the Slides artifact type is available, use it: get its current instructions from the artifact tools and follow them for the file format.
- Otherwise make a `.pptx`, using a PowerPoint skill if there is one.
- If the person names a format, use that.

Never invent a figure, quote, customer, date or source. Where a slide needs something you don't have, word it so it is true without the missing piece, or leave a marked gap, and list it in the review.

Then look at every rendered slide and fix clipped text, overlaps, bad line breaks and weak contrast. If you can't render it, say so in your reply.

### 6. Write the review from the finished deck

Read `references/output-formats.md`, then write `fidelity-output/<deck-name>/review.md` with three parts:

1. **Simple diagram**: one node per slide, grouped into sections, with gaps marked. Mermaid in the file, a visual in the chat.
2. **Written brief**: one sentence per slide on why the audience needs it, placed to the right of that slide in the diagram, with a list below of gaps that need data or guidance.
3. **Tribal affiliation summary**: one paragraph at most per value.

Work from the slides as they ended up, not from the plan. The review is only useful if it describes the real deck.

### 7. Check it

Write the finished deck's slides to `fidelity-output/<deck-name>/titles.txt`, one per line in order, as `Title | Description` with the exact words on the slide. Then run:

```bash
python3 <skill folder>/scripts/check_outputs.py fidelity-output/<deck-name>/review.md fidelity-output/<deck-name>/titles.txt
```

Add `--values N` if the person gave a number other than three. Fix what it reports and run it again.

The script only checks structure. Check these yourself by reading the deck's full text, notes included:

- Nothing in it reveals the private answers.
- The anchor visual appears in full near the start and at the end, and the slides between point back to it.
- Every section starts with an intro slide that has the section's name as its title.
- Each other title is an opinion the slide supports, and has a plain description under it.
- Each summary in the written brief answers "Why does this slide need to exist in order to persuade our audience?", and the slide really does that job.
- Every fact traces to a source the person gave you, or to a finding they chose that the slide cites.
- Every unknown from question 2 is answered on a slide, or has a marked gap in the deck and a line in the review.
- Each claim in the tribal affiliation summary points to something really on the slide it names.

### 8. Hand it over, review first

Show the diagram and its summaries as an inline visual: fill in `assets/review-visual.html` with the same slides, labels and summaries as `review.md`, and pass it to the widget tool. If there is no widget tool, put the Mermaid diagram in the reply instead. Don't show both.

Then put each gap on its slide as a comment, so the person can answer it while looking at the slide. Don't list the gaps in the chat: away from the slides, they are hard to act on.

- Write one comment per gap: what is missing, then one open question that would fill it. Keep it under 40 words and don't suggest answers.
- Check that only the person can open the deck. If other people can, ask before adding comments, because everyone with access can read them.
- Use a tool that can start a comment on the deck. A tool that only replies to comments is not enough. Don't try to add them through a browser: clicking and typing are blocked on Claude's own pages, so don't ask the person to sign in for this.
- Leave the comments unsent to Claude, so they stay as questions for the person.
- Read the comments back to check that each one is on the right slide.
- Comments hold only the gap. The three answers and the tribal affiliation summary never go in them.
- Remind the person to resolve or delete the comments before sharing the deck.

If no tool can start a comment, say so before doing anything else, and offer a removable note on each slide that has a gap. Notes are part of the slide, so they show up if the deck is presented, exported or shared. Say that, and add them only after a yes. Then:

- Save a clean copy of the deck first.
- Use `assets/gap-note.html`: the question on the left, room to type the answer on the right. It sits at the bottom of the slide, over the source line, and must not cover the main content.
- When the person says they are done, read the live slides first, so you keep any other edits they made. Use the answers to update the slides, then remove the notes and their styles. If some gaps are still open, ask before removing those notes.
- Never call the deck finished while a note is still on it.

Then write the tribal affiliation summary as normal text, followed by the deck link. The order matters: the person can react to the review and redirect the work before spending time in the slides.

End by saying which gap matters most. When they say they have answered, read the replies in the comments. Even with only some answers, update the deck and all three outputs together and run step 7 again, so the review never describes an older deck.
