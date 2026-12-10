---
name: create-report
description: "Use before writing an analysis report or a study summary to publish as an HTML artifact (results of an analysis, a diagnostic, a comparison of runs or parameter sets, a summary of past work), in any project such as CDOM or CEM. Gives the fixed structure, the way of writing (the message first, details only when they serve), the look (the Bloom palette and fonts of my slides) and build.py, which turns the body into one self-contained page. Use it instead of a generic document or page. Not for a chat answer, a status update or a subagent report."
---

```text
     ┌───────┐
     │ ◉   ◉ │       C   L   A   U   D   E
     │   ▿   │
     └─┬───┬─┘       Create report: one structure and one look for every
     ┌─┴───┴─┐       report, readable in a minute, also on a phone.
     │ ▓▓▓▓▓ │
     └─┘   └─┘
```

# CREATE REPORT

Every report has the same structure, the same way of writing and the same look, in every project, so that I get the
message in a minute, on a computer as on a phone. Each idea comes as its message first, then what makes it
understood, then what proves it; a detail stays only if the rest needs it. For my reports, this skill replaces the
generic document and artifact design guidance: publish the page `build.py` makes as it is (no dark mode, no
restyling).

Adapted from Victor Mangeleer's `create-report` skill ([VikVador/Claude](https://github.com/VikVador/Claude), commit
`6dff19a`), shared with his agreement: English instead of French and English, the palette and fonts of my slides.

| File                 | Use                                                                    | When              |
| -------------------- | ---------------------------------------------------------------------- | ----------------- |
| `body-template.html` | **Copy** next to the analysis and fill: every element below            | start of a report |
| `style.css`          | the look of every report, inlined by `build.py`: never restyle by hand | never edited      |
| `fonts/`             | Source Sans 3 and Source Serif 4 (OFL 1.1), embedded by `build.py`     | never edited      |
| `build.py`           | **Run** `~/.conda/envs/work/bin/python <skill folder>/build.py body.html report.html` | § 5 |

Related: the `create-figure` skill for every figure, the `create-diagram` skill for every diagram of a mechanism: read
them before drawing the first one. The `create-slides` skill for a talk.

**Contents**

0. In short
1. Structure
2. Writing
3. Look
4. Figures
5. Work order

---

## 0. IN SHORT

1. **Always the same order**: title and two sentences, one section per question, Conclusion then Going further,
   Sources, Versions (§ 1).
2. **The message first**: in each section, and for each idea, the message in plain words, then the intuition, then
   the proof (a number, a figure), then the detail, only if what follows needs it (§ 2).
3. **Every section ends with a figure and its caption**; remarks sit beside what they concern, never at the end.
4. **Mathematics only when it helps**, always in LaTeX, never Unicode maths; numbers rather than adjectives (§ 2).
5. **Nothing said twice**: the results are in the Conclusion only, what remains to do in Going further only.
6. **English**; a Russian version only when I ask for it, translated last (§ 5).
7. **Never invent a reference**: cite only sources that were found and read.
8. **Build, look, publish**: `build.py`, check at phone and computer width, publish as a private artifact, give me
   the link (§ 5).

---

## 1. STRUCTURE

| Part                         | Element                                 | Content                                               |
| ---------------------------- | --------------------------------------- | ----------------------------------------------------- |
| Header                       | `<header>`                              | project and date, the title, two sentences            |
| Sections                     | `<section>`                             | one per question studied, ending with a figure        |
| Conclusion, Going further    | `<div class="closing">`, two boxes      | what each section found; what to check or do next     |
| Sources                      | `<section class="sources">`             | numbered references, when any is cited                |
| Versions                     | `<p class="versions">`                  | commits of the code the results were made with        |

### Header

- First line, small and grey: `Project: <name>` on the left, the date on the right. The name links to the GitHub
  repository of the project when it is known, otherwise plain text.
- **The title says what the report studies**, clearly and with a little character, not only its topic:
  "CDOM: a refractory pool to keep the deep absorption", not "CDOM pools".
- **Two sentences** under it (`<p class="lede">`) recall the goal of the report and its content (what the sections
  are about), with the key words in bold. **No result here**, and no box: the results are in the Conclusion.

### Sections

One section per question studied:

1. **A title that carries the message** of the section, short and expressive: "Photobleaching sets the summer
   minimum", "Same cost, better shelf", rather than "Effect of beta" or "Comparison of the costs".
2. **The text, written as in § 2**: the message, the intuition, the proof citing the figure "(Fig. A)" and the
   sources, then the details that the rest needs, in an "In practice" paragraph.
3. The figure, then its caption. **A section always ends with a figure and its caption.** When a second experiment
   is needed to answer the question, its paragraphs, figure and caption follow, in the same order.

For a report that **summarises past work** (a set of fixes, a port), each section opens instead with three columns,
`<div class="trio">`: the problem met, the solution put in place, and what we observe since (solved or not, in
semibold); then the figure that shows it, and its caption.

**Remarks**: a caution, an assumption, an estimate, something not verified. Never gathered at the end: each is a
short `<aside class="remark">` placed just before the paragraph, the three columns or the figure it concerns. On a
computer it sits in the right margin at that level; on a phone, just above.

### Conclusion and Going further

Two boxes, one under the other, each over the full width.

- **Conclusion** (`box conclusion`): what each section found, numbered, one sentence or a short paragraph per
  section. **In bold, the idea to keep**, a few words that give it at once ("the shelf needs river CDOM, not a
  larger a*"), never a label such as "Cost." at the start.
- **Going further** (`box next`): what remains to check (the remarks of the margin may come back here) and the next
  steps already discussed, each as a sentence or a short paragraph with **the action or the decision** in bold.

### Sources

Whenever results rely on literature or external pages, look for sources and cite them.

- A section "Sources" below the two boxes: a numbered list, one entry per source, always in this format, each entry
  with an id (`<li id="src-1">`):
  `Author, A., Author, B., & Author, C. (Year). Title. Journal or publisher, volume(issue), pages. <DOI link>`.
- In the text, cite like Geophysical Research Letters: the first author in semibold (coloured by the style), then
  the year, linked to the entry: `(<a class="cite" href="#src-1"><strong>Margolin</strong> et al., 2018</a>)`;
  "et al." beyond two authors; without parentheses when the author is the subject of the sentence: "according to
  **Margolin** et al. (2018)".

### Versions

Last line of the page, small: `<strong>Versions:</strong> nemo5.0-bamhbi a1b2c3d (branch cdom)`, the short commit of
each code repository the results were made with (`git -C <repo> rev-parse --short HEAD`, its branch from
`git -C <repo> branch --show-current`), followed by `+ uncommitted changes` when `git -C <repo> status --porcelain`
is not empty, and the executable or configuration when it matters (`BLD/bin/nemo_cdomr.exe`). Not needed when no
code was run.

---

## 2. WRITING

**Each idea, in this order:**

| Step        | What                                                                     | Example                                          |
| ----------- | ------------------------------------------------------------------------ | ------------------------------------------------ |
| Message     | what to keep, in one sentence, without any symbol                        | "The deep CDOM is old and does not decay."      |
| Intuition   | why or how, in simple words or an image                                  | "Centuries of mineralisation left it behind."   |
| Proof       | the number or the figure that shows it                                   | "a412 rises from 0.10 to 0.30 m⁻¹ (Fig. B)."    |
| In practice | the mechanism, the maths, the settings: a short paragraph, only if needed | "A second pool with kR = 3e-6 d⁻¹ holds it."   |

- **Keep only what the reader needs at that point** to understand what follows or to take the decision of the
  report. Anything else goes down into "In practice", or out.
- **Paragraphs**: one idea each, but one idea may take several sentences: group them rather than stacking
  two-line paragraphs. "In practice" paragraphs open with these words in bold.
- **Bold**: the idea to keep or a concept named for the first time, a few words, never a whole paragraph.
  **Amber** (`<em>`): the one or two words that carry the message of a section.
- **Mathematics**: only when a formula says something the words do not; the message never needs it. When used,
  always in LaTeX, the same everywhere: `\( … \)` inline and `\[ … \]` apart, rendered by MathJax (`build.py` loads
  it), e.g. `\(K_d(490)\)`, `\(a^{*} C\)`; never Unicode maths and never `<sub>`. Follow the notation of my slides
  (the three "Maths" slides of `template.md` in verezem/Talks): a tracer name in a subscript upright
  (`C_{\mathrm{DOC}}`), chemical species upright (`\mathrm{O_2}`), the wavelength as an argument in nm, never a
  subscript (`K_d(490)`, `E_d(\lambda, z)`), a unit after a thin space (`0.12\,\mathrm{m^{-1}}`). Plain numbers with
  their unit stay in the text: "2.8 times", "4 h", "12 years".
- **Spell out every variable and acronym** at its first use, in the text and in the figures: "coloured dissolved
  organic matter (CDOM)", so that a reader from outside the project understands.
- Simple words, numbers rather than adjectives. Say what was measured and what was estimated; give your own
  conclusions, not only the results.
- Small tables only for exact numbers (4 to 5 columns, short cells, inside `<div class="table-wrap">`); never a
  table where a figure works. One question, one figure: an exploratory sweep stays out of the report.
- **English by default.** A Russian version only when I ask: every text then exists in English and in Russian, as
  sibling elements marked `lang="en"` and `lang="ru"` (a whole block, or a `<span>` inside a caption, a legend or the
  header), with the toggle of the comment at the top of `body-template.html`. Figures are made once, in English.

---

## 3. LOOK

Fixed by `style.css`, in the Bloom palette of my slides (`theme/bloom.css` of verezem/Talks), one job per colour:

| Colour                    | Job                                                                            |
| ------------------------- | ------------------------------------------------------------------------------ |
| Deep teal `#0e3a4a`       | titles, bold, the Fig. letters                                                 |
| Amber `#c27c0e`           | the 1 or 2 message words of a section (`<em>`); the Going further box          |
| Teal `#17808f`            | mathematics, links, cited authors, list markers; the Conclusion box; never for emphasis |
| Slate `#24313a`           | the text; grey `#555b66` for captions, the two header sentences, details       |
| Slate grey `#5b6472`      | remarks (red is kept for problems)                                             |

- **The fonts of my slides**: Source Serif 4 for the titles, Source Sans 3 for the text, embedded in the page by
  `build.py` (nothing to install, nothing loaded from the web); a monospace only for code and file names. **Two
  weights**: regular and semibold. No italic, no capitals for emphasis, no letter-spacing.
- **Four sizes**: title 34 px, section 20 px, text 16 px; captions, tables, remarks and header details 14 px.
- **Off-white page (`#f7f7f5`)** whatever the theme of the reader (no dark mode). Figures keep a white background;
  the page blends it into its own colour. No frame or background around the figures. The curves named in a caption
  keep the colours of `plot_style.py` (the `create-figure` skill).
- **Text justified and hyphenated** in its language: paragraphs, bullets, captions, remarks.
- **Boxes**: only the two closing ones, framed, without a tint, one under the other over the full width.
- **Width**: one column of 960 px; every figure takes exactly that width. Space between paragraphs (20 px), above
  each figure (28 px), and between a section title and its first paragraph (22 px).

---

## 4. FIGURES

- Matplotlib figures following the `create-figure` skill (and its `plot_style.py`), saved as PNG at `dpi=256`,
  without a title of their own: `<figure><div class="plate"><img …></div><figcaption>…</figcaption></figure>`.
- **Captions**: the style adds "Fig. A.", "Fig. B.", … in order. Then two parts:
  1. what the figure shows, in a few words, in semibold (it plays the role of the figure title);
  2. how to read it: the x axis, the y axis, and what each curve is, the word naming a curve in semibold and in the
     colour of that curve: `<span class="blue">deep east</span>` (classes `blue`, `amber`, `green`, `vermilion`,
     `grey`, the colours of `plot_style.py`).
- **Diagrams and animations** of a mechanism (a model scheme, fluxes between tracers, a light model, a calibration
  loop) follow the `create-diagram` skill: inline SVG drawn with its `diagram.js` (copied next to the body, inlined
  by `build.py`), inside `<div class="plate">`, with a caption like any figure (lettered too).

---

## 5. WORK ORDER

1. Write the analysis script and the figures in the analysis folder of the project, never inside a code repository
   (for CDOM, the folder named in the project's `CLAUDE.md` or memory, such as `VALID/`; none named → ask me once
   where, then reuse it).
2. Copy `body-template.html` next to them and write the whole report in English, as in § 2: gather the data, run the
   analysis, draw the figures, write each section message first.
3. Read the draft once more as the reader: does each section give its message in its first sentences? Is every
   sentence needed at that point? Is anything said twice? Fix it.
4. **Russian only when I asked for it**, as the last writing step, with one subagent with the model `sonnet` (a
   mechanical step): run `cp body.html body.en.html`, add an empty `lang="ru"` sibling after every `lang="en"`
   element (mark the English ones first if the draft has no `lang`), then give it `body.html` and this rule:
   "fill every empty `lang="ru"` element with a faithful Russian translation of its English sibling, scientific
   terms as used in Russian oceanography; change nothing else". Then `diff body.en.html body.html`: every changed
   line must be a `lang` one; delete `body.en.html`.
5. `~/.conda/envs/work/bin/python <skill folder>/build.py body.html report.html`.
6. When a browser is available, look at the page at phone width (about 400 px) and at computer width (about
   1440 px), in each language: no horizontal scroll, remarks in place, the two boxes one under the other.
7. Publish it as a private artifact (at most 16 MB: `build.py` prints the size; above, lower the dpi of the figures
   or split the report); keep the same file path to update the same artifact. Never share it further yourself.
8. Reply in the language I write in, with the link and the points of the Conclusion.
