# furb-shelf

A [furb](https://github.com/uael/furb) kit that keeps the learnings of a person with each chain.

- Before each compaction, the chain loads the skill `learn`, captures what it holds from its own context, and commits
  the capture. Shelf checks that commit, and asks once again when it is missing. Then the chain chooses what the
  compaction keeps.
- When a chain starts, it loads each skill of `~/.agents/skills` whose metadata `github` names the organization, the
  repository or the branch of the folder of the chain, each after its parent.
- When a chain waits longer than its cache lives, and its last reply read 150,000 tokens or more, Shelf compacts the
  chain before the cache ends, so the next reply does not write the whole context again.

## Install

Clone the repository, then turn the kit on in `config.json` of the config directory of furb, `~/.config/furb` by
default:

```json
{ "skills": { "shelf": "<the folder of the clone>" } }
```

## Use

Shelf needs two things:

- A git repository of learnings at `~/.agents`, with a skill `learn` in `skills/learn/SKILL.md` whose section Capture
  says how to record a chain there. Each capture commit holds the line `session <id>`, where the id is the name of the
  scratch folder of the record, and the line `captured until "<act>"`.
- Skills in `~/.agents/skills` that name the projects where they apply, such as:

```markdown
---
name: my-project
description: Use when working on my-project.
metadata:
  parent: my-org
  github: >-
    https://github.com/me/my-project
---
```

A kit of your own can change `IDLE`, the seconds of the wait, and `IDLE_TOKENS`, the least size of a chain that Shelf
compacts when it waits.
