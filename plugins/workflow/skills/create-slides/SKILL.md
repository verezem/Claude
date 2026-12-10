---
name: create-slides
description: "Use when I ask for slides, a deck, a talk or a presentation (progress meeting, group meeting, a talk to people who do not know my work), built from the session or a project such as CDOM or CEM; also to change or rebuild one of my talks. Opens with a fixed list of questions, builds the deck from my Marp repository (verezem/Talks) and drafts it as a private artifact. Use it instead of PowerPoint or generic slide tools unless a .pptx file is asked for."
---

```text
     ┌───────┐
     │ ◉   ◉ │       C   L   A   U   D   E
     │   ▿   │
     └─┬───┬─┘       Create slides: a talk from my template,
     ┌─┴───┴─┐       so that I think and discuss instead of formatting.
     │ ▓▓▓▓▓ │
     └─┘   └─┘
```

# CREATE SLIDES

This skill is the **procedure**: the questions, the draft, the checks. The **slide rules** are in `template.md` of the
repository, one per slide in a yellow box: they win over anything you remember. Never change the design or the rules
without asking me. The same steps make a progress-meeting deck or a talk to people who do not know my work: every part
of the deck is an option, chosen in a fixed list of questions before any slide.

| In [verezem/Talks](https://github.com/verezem/Talks), one branch, `main` | Holds |
| ------------------------------------------------------------------------- | ----- |
| `template.md`, `palettes.md`, `theme/`, `media/`, `logos/`, `team/`, `projects/`, `scripts/`, `assets/` | everything to make a talk: the rules, the theme, the title art, the logos, the faces and `people.yaml`, one `project.yaml` per project, the build scripts |
| `drafts/YYYY-MM-DD-name/`                                                  | the talk being written (`talk.md` and `figures/`), ignored by git             |

The machinery (Marp, build and artifact scripts, the slide classes) comes from Victor Mangeleer's `VikVador/Talks`; the
look, the palettes and the rules for my notation are mine.

**Contents**

0. In short
1. Get the repository
2. Ask first: the questions list
3. Write the deck
4. Check the figures and the slides
5. Draft as an artifact, iterate
6. Checklist

---

## 0. IN SHORT

1. **The repository**: pull `main`, read `template.md` in full before any slide (§ 1).
2. **First reply = the questions list**, in its fixed format, then stop and wait; after my answer, send the updated
   list and draft only on my yes (§ 2).
3. **Never invent** a result, a number or a citation: a visible placeholder instead, and say so.
4. **One experiment = an analysis slide, then a result slide** (figure as large as possible, caption, one box) (§ 3).
5. **Figures drawn for the slide** (about 1080 × 350 px), then **one agent reviews only the figures** (§ 4).
6. **Draft as a private artifact**, iterate at the same link (§ 5). Talks never go to GitHub: only the template does.

---

## 1. GET THE REPOSITORY

1. Find the clone of `verezem/Talks`: on Lucia `~/Talks`; elsewhere, a folder whose remote is `verezem/Talks`.
   None: `git clone git@github.com:verezem/Talks.git ~/Talks` (ask me first if it fails: keys or HTTPS token).
2. `git -C ~/Talks switch main && git -C ~/Talks pull`, then `npm install` in `~/Talks` if `node_modules/` is missing.
   No `node`: try `module avail nodejs` and `ml nodejs`; still none, **ask me** before installing anything.
3. **Read `template.md` in full** before writing a single slide, every time: its slides are the rules, its last slide
   draws the structure of a deck.
4. List the projects: one folder per project in `projects/`, each with a `project.yaml` (`title`, `university`,
   `logo`, `paper`, `repository`, `folder`, `videos`). Question 4 offers exactly these, nothing hard-coded.

---

## 2. ASK FIRST: THE QUESTIONS LIST

Your first reply, before writing anything, is this list, in English, in exactly this format; then **stop and wait**.
Read my request first: what it already answers gets its `[x]`; everything else gets its default.

- Options are written `` `[x]` `` (chosen) or `` `[ ]` `` in inline code: never Markdown task lists (`- [x]`),
  which render the checked text struck through.
- Every point you propose (Progress, experiments, What's next) starts with a **bold keyword**, so I can cite it.
- The points of questions 5, 6 and 7 come from the session: figures made, numbers, problems met, open choices.
- Question 4 lists one line per folder of `projects/` (its `title`, `university`). A project gets `[x]` when a git
  remote of the session is its `repository`, or when the session runs inside its `folder`; none otherwise.
- Question 9 has one line "For the project …" per project selected in question 4, and none if no project is selected.

````markdown
```text
──────────────────────────────────────────────────────────
                     BUILDING THE TALK
──────────────────────────────────────────────────────────
```

Answer only what you want to change: without an answer, I keep the checked boxes.

**1. Title**
- `[x]` My default title (Coupled Ocean, Biogeochemistry and Optics Modelling of the Black Sea)
- `[ ]` The title of the project selected in 4
- `[ ]` A new title to propose

**2. Title slide**
- `[x]` With the head of group
- `[ ]` Me alone

**3. Palette**
- `[x]` bloom
- `[ ]` coccolith
- `[ ]` euxinia

**4. Project**
- `[ ]` <title of a project of projects/> (<university>)
- `[ ]` New project slide (give its name and university)
- `[x]` No project (only Progress if there is one, or straight to the experiments)

**5. Progress**
- `[x]` A Progress slide, with these points:
  - `[x]` **<Keyword>**: <what we worked on, in a few words>.
- `[ ]` No Progress slide

**6. Experiments**
- `[x]` **<Idea>**: show that <the result>. Figure: <what it shows>. Box: <Key result | Problem | Choice>.

**7. What's next**
- `[x]` A What's next slide, with these points:
  - `[x]` **<Keyword>**: <a direction of the work>.
- `[ ]` No What's next

**8. Sources**
- `[x]` A Sources slide
- `[ ]` No Sources

**9. Colleagues**
- `[x]` Cite no one
- `[ ]` Name colleagues on the title slide:
  - For the project <project selected in 4>: …
````

Then:

1. An unanswered question keeps its `[x]`. Apply my answers, send the **whole updated list**, and ask
   "Do you agree with all the choices?".
2. Draft only after my yes. A new title or a new project without its name or university: ask, never guess.
3. **No face photos on the slides** (this overrides the template's "Citing lab people" slide: never use `.team`).
   Colleagues I name go on the title slide only: in its `credits` block, a `<b>WITH</b>` line after the presenter,
   names with the affiliation superscripts of the template (and their role in a few words if I gave it). The talk folder is
   `drafts/YYYY-MM-DD-<short name>/`, from today's date and the title or project.
4. When you suggest colleagues to cite, never propose people who have left the group: **Evgeny Ivanov, Lauranne
   Alaerts, Riana Ny Randresihaja** (their photos stay in `team/` for old talks). **Lev Malcev** is a technician, not a
   scientist: do not propose him as a scientific contributor. Who did what (as of 2026-12): **Luc Vandenbulcke**, the
   NEMO 5.0-BAMHBI port; **Mathurin Choblet**, the physics setup and the river forcing; **Loïc Macé**, data only (CDOM
   table, Argo), on the slides that show his data.

---

## 3. WRITE THE DECK

- Copy `template.md` into `drafts/YYYY-MM-DD-<name>/talk.md`, keep its front matter (set `theme` and `title`) and
  the title slide chosen in question 2, exactly (only the title text changes, if question 1 says so). Delete every
  other slide you do not use.
- **Remove every yellow `rule` box, every `guides` div and every `<!-- RULE … -->` comment**: Marp would turn the
  comments into speaker notes. Check with `grep -nE 'class="(rule|guides)|RULE' drafts/<talk>/talk.md`: nothing.
- Paths from a talk: shared files as `../../media/…`, `../../projects/…`, `../../logos/…`, `../../team/…`; the talk's
  own figures in `drafts/…/figures/`, linked as `figures/…`.
- Structure (the last slide of the template draws it): title → for each project, its project slide (and its recap
  videos, if its `project.yaml` lists some) → Progress → the experiments → Summary → What's next; then Sources.
  No project: no project slide.
- **Each experiment**: an **analysis** slide (`## name of the experiment`, then what we did: question, setup, the
  numbers that define it, no box), then a **result** slide (class `result`: the figure, the caption starting with
  **Figure 1.**, **2.**, … in slide order, numbers never letters, exactly one one-line box). Add an explanation slide only when the result
  needs a why that is not a figure.
- **Boxes** say what the figure means for us: check each one against its figure, never claim more than it shows.
- **Code** on a slide: a fenced block with its language (` ```python `), shown by the theme as one GitHub-like grey
  box with compact lines; short lines, and the comments aligned in one column to the right of the longest line.
- **Summary**: every Key result, every Problem, every Choice, one line each, in three columns (the third only if
  there is a choice). Problems to solve are only the ones still open: a problem the deck already mitigates (e.g. by the
  next experiment) shows up as that experiment's Key result, and work under development is not a problem. Put the
  main open problem first. **Sources**: every model and library used (name, use, link), then the sources not credited in
  a footnote; a project paper from its `project.yaml`.
- **Maths** follows the three notation slides of the template (chemical species upright, wavelength as an argument,
  model and observation as upright subscripts).
- Every slide follows its rule in the template: one idea, *we* not *I*, text always justified (the theme does it),
  colours with one job each, credits in one footnote, no speaker notes, English only.

---

## 4. CHECK THE FIGURES AND THE SLIDES

1. **Draw every result figure for its room on the slide**: about **1080 × 350 px** under a one-line caption and a
   one-line box, so `figsize` about 9.8 × 3.2 in, PNG at dpi 256, fonts at least 9 pt at that size. One figure per
   slide: never a multi-row figure shrunk to fit, never "top row / bottom row" in the text. Maps: one shared
   colour bar, units in the label, the same projection for every map of a deck.
2. Build: `bash scripts/build.sh drafts/<talk>/talk.md`. Then render every slide to PNG and look at each one:
   `CHROME_PATH=<chrome> npx marp --no-stdin --html --allow-local-files --images png --theme-set theme -o
   drafts/<talk>/png/s.png -- drafts/<talk>/talk.md`. Check: nothing overflows, every box ends at the same height,
   the maths renders, no `.team` photo is left.
3. No Chrome on the machine (usual on Lucia login nodes): ask me once whether to install
   `npx @puppeteer/browsers install chrome-headless-shell@stable` (about 200 MB, in `~/.cache`); if I say no, skip
   the PNGs and tell me the slides were not looked at.
4. **Then launch one agent for the figures only, with the model `sonnet` and the effort `low`** (a closed list to
   check): its brief opens with `create-slides (verezem/Talks)`, then gives it the PNGs of `figures/` and of each
   result slide, and asks it to list, per figure, legends or labels drawn over the data, overlapping or cut text,
   ticks unreadable at the size shown, and a figure that leaves the slide half empty. Nothing else.
5. Fix what it finds (redraw), rebuild, and only then show me the draft.

---

## 5. DRAFT AS AN ARTIFACT, ITERATE

1. Stage it: `bash scripts/artifact.sh drafts/<talk>/talk.md OUTDIR`, with `OUTDIR` an **absolute** folder outside
   the repository, e.g. `$TMPDIR/talk-<talk>` (the script empties it first).
2. **Publish it as an artifact** (private): `OUTDIR/index.html` as the page, every other file of `OUTDIR` in `files`
   under its path inside `OUTDIR`. Give me the link. No artifact tool in this session: build a PDF instead
   (`bash scripts/build.sh drafts/<talk>/talk.md --pdf`, needs Chrome as in § 4) and tell me its path.
3. **Iterate with me on that artifact**: after each change, rebuild, stage into the same `OUTDIR` and publish the same
   artifact again, so the link stays the same.
4. **Never commit a draft** (git ignores `drafts/`) and never push a talk anywhere. A PDF only if I ask for one.

To change the template, the theme or the projects: ask me first, then commit on `main` of `verezem/Talks` and push.
This skill lives in `verezem/Claude` (`plugins/workflow/skills/create-slides/`): change it there, never in
`~/.claude/plugins/`. Add a project: a folder in `projects/` with its `project.yaml`, on my yes.

---

## 6. CHECKLIST

- [ ] Did the first reply send the questions list in its fixed format, and did I say yes to the updated list?
- [ ] Is every result, number and citation from the session or from me, with placeholders for the rest?
- [ ] Is every experiment an analysis slide then a result slide, with one box checked against its figure?
- [ ] Do the figures fill their room, with captions numbered Figure 1, 2, … and boxes ending at the same height?
- [ ] Did one agent review the figures only, and were its findings fixed?
- [ ] Are the rule boxes, guides and RULE comments gone, and do the Summary and Sources collect what they should?
- [ ] Is the draft a private artifact (or a PDF), with nothing committed or pushed?
