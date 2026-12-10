# Claude skills

My Claude Code skills, as a plugin marketplace: one install gives every machine (Lucia, my Mac) the same skills, and
one push updates them all. Structure and several skills come from Victor Mangeleer's
[VikVador/Claude](https://github.com/VikVador/Claude), shared with his agreement.

| Skill            | Use                                                                                          |
| ---------------- | -------------------------------------------------------------------------------------------- |
| `cluster-lucia`  | Lucia rules: account `bsmfc`, partitions, BUh credits, scratch wipes, quotas, modules         |
| `cluster-remote` | a Claude Code session kept alive in tmux on a login node, driven through Remote Control      |
| `create-slides`  | progress-meeting slides from my Marp template [verezem/Talks](https://github.com/verezem/Talks) |
| `create-figure`  | rules for scientific figures and maps, `plot_style.py`, `maps.py` (from VikVador/Claude)      |
| `create-report`  | one-page HTML analysis reports in the look of my slides, `build.py` (from VikVador/Claude)    |
| `create-diagram` | step-by-step animated diagrams of a mechanism, `diagram.js` (from VikVador/Claude)            |

## Install on a machine

```bash
claude plugin marketplace add verezem/Claude
claude plugin install workflow@verezem-skills
```

Update after a push: `claude plugin marketplace update verezem-skills && claude plugin update workflow@verezem-skills`
(or turn on auto-update for the marketplace in `/plugin` → Marketplaces).

## Change a skill

Edit it here (never in `~/.claude/plugins/`), follow `SKILL-TEMPLATE.md`, run `claude plugin validate .`, bump the
`version` in `plugins/workflow/.claude-plugin/plugin.json`, commit and push.
