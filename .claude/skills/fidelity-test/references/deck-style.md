# Deck style

These decks are for internal use. The style should be plain, consistent and quick to read, so the discussion is about the content.

## Rules for every deck

These hold whichever style is used.

- **Short, opinionated titles.** 6 words at most, taking a side: "Stop answering the same questions", not "Support overview" and not "Support tickets doubled this year while headcount stayed flat". Someone reading only the titles should follow the argument and feel pushed toward the decision. This takes priority over a deck tool's own advice to use topic titles.
- **A plain description under every title.** One line, in smaller and lighter type, with the full takeaway: "Tickets doubled this year while headcount stayed flat". The title persuades and the description informs, so keep the opinion in the title no stronger than the slide can support.
- **The cover title is short and direct.** About 8 words at most, naming what the audience will get: "How to Cut Support Costs This Year", not "Some questions to consider before we plan support changes". Save the argument for the slides.
- **One idea per slide.** If a title needs "and", consider two slides.
- **Few words.** Keep body text to what supports the title. Put explanation in the speaker notes, and keep private answers out of them.
- **Sources in a small footer** on any slide with an outside fact or figure.
- **One anchor visual.** Every deck has one image or diagram that carries its whole argument, and keeps coming back to it. See "The anchor visual" below.
- **Show it as well as say it.** Every slide has at least one visual. Put a small icon beside each main phrase, and use the same icon for the same idea all through the deck. Show the logo of any company or product a slide names.
- **Every image does a job.** It names something, or helps people find it again. No stock photos, gradients or pictures that only fill space.
- **Readable from the back of a room.** On a 1920×1080 slide, titles are at least 52px, body text at least 28px and footers at least 24px. Keep contrast at 4.5:1 or better.

## The anchor visual

People remember one picture better than ten slides. Choose one that shows the argument as a whole: a timeline of what has to happen, a map of the options, a cycle, a before and after. The deck then uses it three ways:

1. **In full, early**, on the slide that explains why the rest of the deck matters.
2. **As a small marker** on every later content slide, in the same place each time, with the current part highlighted. It tells the audience where they are.
3. **In full again at the end**, showing what is decided now and what comes next.

Keep its parts, order, names and icons the same each time. If a slide doesn't fit any part of it, either the slide or the visual is wrong. Three to five parts are enough.

## Section intro slides

Every section starts with an intro slide, so people always know which part of the argument they are in and what comes next. In the first section it comes right after the cover.

- **Title:** the section's name, exactly as it appears in the review. It is a signpost, so it doesn't have to take a side like other titles.
- **Description:** one plain line on what the section will show.
- **Visual:** all the sections in a row, each with its own icon and name, with the current one highlighted, plus "Part 2 of 4". Use icons that don't already mean something else in the deck.
- **Look:** the same layout every time, on a light tint of the accent color, so it stands apart from the content slides.
- Nothing else goes on it. The anchor visual's marker isn't needed here.

## Logos

Get a logo from the company's own site or a public icon library, look at the file before using it, and don't redraw or recolor it beyond the company's own color. Use a logo to identify a company the slide names, never to suggest it made or endorses the deck. If you can't get a clean one, use the name alone.

## Layouts

Reuse these so that slides of one kind look alike. Skip any the story doesn't need.

| Layout | Use it for |
|---|---|
| Title | A short deck title, one-line summary, a small version of the anchor visual, presenter, date |
| Section intro | The start of every section. See "Section intro slides" below |
| Statement | One claim or definition, set large |
| Text | Two to four short supporting points, each with an icon |
| Comparison | Two or three options side by side, the recommended one marked |
| Timeline | Events or phases in order |
| Chart or diagram | A picture of data or of how parts relate, filling most of the slide |
| Decision and next steps | What the audience is asked to decide, then owner and date |

## Gaps left for the person

When something is missing and the person will fill it in later, leave room for it in the deck:

- Put a box where the missing piece belongs, at the size the real content will need, with a dashed border and the second background tone.
- Start its text with **"To add:"** and say exactly what goes there: "To add: a customer that cut ticket volume with a help center, with one before-and-after figure".
- Build the rest of the slide around it, so filling it in needs no new layout. If a slide would be all gap, keep the slide, with its title and one box per missing item.
- Make it obviously unfinished, so nobody presents it by accident. Never fill it with sample names or numbers that could pass for real.
- Word it for anyone who might open the deck. "To add: customer example" is fine. "I couldn't find any proof" is a private answer.

## Default style

| Part | Value |
|---|---|
| Background | `#FCFCFC`; second tone `#F3F4F6` |
| Text | `#16181D`; secondary `#565C66` |
| Accent | `#1F5FBF`, for the one thing to notice on a slide |
| Lines | `#DADDE2` |
| Typeface | Inter throughout; headings 600, body 400 |

## Matching a website

Take the **colors, typefaces and overall feel**. Keep the layouts above: websites are built for scrolling and selling, and their layouts make poor internal slides.

1. Open the site in a browser and take a screenshot. Read the computed styles for the page background, body text, `h1`, `h2`, the main button and card borders. Measured values beat judging by eye.
2. Fill in the same five parts as the default table. The main button's color is usually the accent.
3. If a typeface isn't freely available, use the closest one that is and say so.
4. Darken or lighten any color that fails the contrast rule.
5. Don't copy the site's illustrations, photos or slogans, or put its logo on the cover. Logos that identify a company a slide names are fine (see "Logos").

If the site can't be opened, use the default style and say so.

For an existing deck or brand guidelines, fill in the same five parts from that file.

## Saving the style

Save the result to `fidelity-output/style.md`: the source, the date and the five parts. Next time, offer it as "Same style as last time?" The default doesn't need saving.
