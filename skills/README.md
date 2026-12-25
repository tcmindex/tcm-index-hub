# `skills/` · Agent Skill Registry

All files follow the **Agent Skills** convention (YAML frontmatter with `name` +
`description`, then Markdown instructions), so they can be dropped into
`~/.cursor/skills/`, `~/.claude/skills/`, a Gemini CLI / OpenAI Codex skills folder,
or served by an MCP-capable client.

| Path | `name` | Scope |
| :--- | :--- | :--- |
| [`../SKILL.md`](../SKILL.md) | `tcm-index-hub` | Root skill: hub overview, REST API, MCP surface, routing, guardrails |
| [`tcm-index-retrieval/SKILL.md`](tcm-index-retrieval/SKILL.md) | `tcm-index-retrieval` | Search / list / resolve papers & entities |
| [`tcm-statistics-tables/SKILL.md`](tcm-statistics-tables/SKILL.md) | `tcm-statistics-tables` | Aggregate statistics JSON & Markdown 三线表 |
| [`tcm-cyp450-ddi/SKILL.md`](tcm-cyp450-ddi/SKILL.md) | `tcm-cyp450-ddi` | CYP450 / P-gp / DDI / pregnancy safety signals |
| [`tcm-multilingual-seo/SKILL.md`](tcm-multilingual-seo/SKILL.md) | `tcm-multilingual-seo` | 6-locale SEO metadata, dataset cards, CFF/BibTeX/DOI |
| [`tcm-index-tools.json`](tcm-index-tools.json) | — | Machine-readable MCP tool manifest (tool → REST endpoint → fields) |

## Install for a coding agent

```bash
# Cursor / Claude Code (user-level)
cp -r skills/tcm-index-* ~/.claude/skills/
cp SKILL.md ~/.claude/skills/tcm-index-hub/SKILL.md

# Or just point the agent at this repository root and let it read SKILL.md.
```

## Contract source of truth

- REST endpoints & params: `website/src/services/tcmApi.ts`, `website/local_api_server.py`
- Domain ids & aliases: `website/adapters.py` (`DOMAIN_TO_TYPE`, `TYPE_TO_DOMAIN`, `DOMAIN_CN`),
  `website/local_api_server.py` (`DOMAIN_ALIASES`, `PAPER_DOMAIN_DIRS`)
- Workspace assets: `Paper_Workspaces_4Domains/<workspace>/<folder>/` (9 files per topic)
- Counts: `../hub_stats.json`; naming: `../repo_naming_manifest.json`; DOI: `../doi_registry.json`

License: CC BY 4.0 · TRANSCEND DATA LLC (Wyoming, USA) · https://www.tcmindex.top
