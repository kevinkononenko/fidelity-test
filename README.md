# Fidelity test

A Claude Code skill that builds a presentation around what you privately want from it, then shows you how it did that on one short page, so you can check the work without hunting through every slide.

It goes with the post "Why isn't all knowledge work as verifiable as coding?"

## The idea

When you make a slide deck, you are working on two problems at once:

- **Personal understanding:** Do I understand this topic well enough to call it done, or do I need more evidence?
- **Tribal affiliation:** What does this audience want to see, and how will this affect my standing with them?

Those two judgments decide whether something is ready to share. They almost never get written down, so an AI never sees them, and you spend the afternoon editing the result.

A fidelity test makes them explicit, in private. You answer three questions before the work starts. When the work is done, the AI explains its decisions back to you against those answers. This adds two steps, some extra input and a short page to review, and in return you get output you can verify.

## What you put in, and what you get back

| | You put in | You get back |
|---|---|---|
| **Personal understanding** | 1. What are you personally trying to achieve here? Make it as selfish as possible.<br>2. What do you still feel is a mystery/is unknown before we start this? | **A simple diagram** of what was built and where gaps remain<br>**A written brief** on why each slide is there, and what still needs your input |
| **Tribal affiliation** | 3. What are three values that your audience has which will impact how they view your work? You can be as short as one word for each. | **A summary** of how each value shaped the deck, with one paragraph at most per value |

You also put in your source material, such as a document, PDF or notes, and you get back the presentation.

The post describes this for any kind of knowledge work. This skill only covers presentations.

## Install

You need [Claude Code](https://claude.com/claude-code) and Python 3, which runs the skill's structure check.

To try it with the test data, clone this repo and start Claude Code inside it. The skill loads by itself.

To use it in all your projects, clone the repo, then copy the skill into your personal skills folder:

```bash
git clone https://github.com/kevinkononenko/fidelity-test.git
```

```bash
mkdir -p ~/.claude/skills && cp -R fidelity-test/.claude/skills/fidelity-test ~/.claude/skills/
```

## How to use it

**1. Ask for a presentation and attach your material.**

```text
/fidelity-test Turn this PDF into a presentation for my product team
```

**2. Answer the three questions.** They appear one at a time, with an open text box for each. You won't see suggested answers, because these are your own judgments and a suggestion would steer them. Be as blunt as you like, because the answers are only for you.

After the second question, you choose what happens with anything you said is missing:

- **I will fill it in later:** the deck gets a clearly marked gap where each missing piece belongs.
- **Help me research it:** Claude asks what you need before it searches, then shows you what it found so you can choose what goes in.

Two optional questions follow, about other context and about a style to match.

**3. Review the short page first.** You get the diagram, the brief and the values summary before the link to the deck. Spend a few minutes there and look for:

- a slide whose reason for being there doesn't convince you
- a gap that only you can fill
- a value that barely shaped the deck

**4. Give feedback, then open the deck if you need to.** Claude updates the deck and the review together, so the review always describes the current version.

## What the review looks like

This is a made-up example. Each slide is on the left, in the exact words used on the slide. To its right is one sentence answering "Why does this slide need to exist in order to persuade our audience?" A dashed border and ⚠ mark a gap.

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

**Gap to fill:** Slide 4 needs data. The 60% share is an estimate; export the ticket tags to confirm it.

**Frugality** (one of the audience's values): The ask is one person for one quarter, and slide 6 puts the cost beside the support hours it would save. Slide 3 leads with flat headcount, so the audience sees restraint before it sees a request.

## Your answers stay out of the deck

The three questions only work if you can answer them honestly, so the skill is told to keep your answers and the review out of the slides, speaker notes and file names. They are saved in `fidelity-output/`, which git ignores.

Two things to know before you share a deck:

- **Read it once yourself, notes included.** The skill checks for private wording, but that check is Claude reading its own work, not a guarantee.
- **Clear any gap comments or notes.** With your approval, open questions can be placed on the slides so you can answer them there. Remove them before anyone else sees the deck.

As with anything you type into Claude, your answers go to Anthropic to be processed.

## Every deck follows a few rules

- After the cover, slide titles are 6 words or fewer and take a side. A plain description sits underneath.
- Every section opens with an intro slide that shows where you are in the talk.
- One main visual carries the argument. It appears in full near the start and at the end, and as a small marker in between.
- Every slide has at least one visual.
- Facts must come from your material or from research you approved. Anything missing is marked as a gap, not made up.

To change these, edit [deck-style.md](.claude/skills/fidelity-test/references/deck-style.md). The title length and section intros are also enforced in [check_outputs.py](.claude/skills/fidelity-test/scripts/check_outputs.py).

## Test data

The repo includes a real source document and the deck made from it:

- **Input:** [vibecoding-product-summary.pdf](.claude/skills/fidelity-test/evals/vibecoding-product-strategy/files/vibecoding-product-summary.pdf), five pages of rough product notes
- **Output:** [vibecoding-product-roadmap.pdf](.claude/skills/fidelity-test/evals/vibecoding-product-strategy/example-deck/vibecoding-product-roadmap.pdf), a 16-slide deck

The deck took several rounds of feedback, and the company examples in it were added along the way, so don't expect one run to match it. The answers and review behind it are private, so they aren't here.

To try it yourself, start Claude Code in this repo and paste:

```text
/fidelity-test Turn .claude/skills/fidelity-test/evals/vibecoding-product-strategy/files/vibecoding-product-summary.pdf into a presentation for my product team
```

The [same folder](.claude/skills/fidelity-test/evals/vibecoding-product-strategy) has a test case with a prompt, made-up answers and a list of what a good result includes.

## What's in the skill

| Path | What it does |
|---|---|
| [SKILL.md](.claude/skills/fidelity-test/SKILL.md) | The steps Claude follows |
| [references/](.claude/skills/fidelity-test/references) | Rules for the deck's style and the review's format |
| [assets/](.claude/skills/fidelity-test/assets) | The question form, the review visual and the gap note |
| [scripts/check_outputs.py](.claude/skills/fidelity-test/scripts/check_outputs.py) | Checks that the review matches the deck and follows the rules |
| [evals/](.claude/skills/fidelity-test/evals) | The test case and test data |

## License

[MIT](LICENSE). You can use, change and share this, as long as you keep the license notice. The company names and logos in the example deck belong to their owners and aren't covered by it.
