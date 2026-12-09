# Claude skills

- One plugin, `plugins/workflow`, listed in `.claude-plugin/marketplace.json`. Every
  `plugins/*/skills/*/SKILL.md` follows `SKILL-TEMPLATE.md`: read it before creating or editing a skill.
- After an edit: check the sizes (`wc -lc plugins/*/skills/*/SKILL.md`: at most 400 lines and 20 000 characters),
  run `claude plugin validate .`, bump `version` in `plugins/workflow/.claude-plugin/plugin.json` (otherwise
  machines keep their cached copy), commit and push `main`.
- Several skills were first written by Victor Mangeleer (`VikVador/Claude`), shared with his agreement; check his
  repository for improvements before rewriting one of them.
