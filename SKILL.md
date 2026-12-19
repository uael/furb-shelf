---
name: shelf
description: Keeps the learnings of a person with each chain of furb. Use when a chain must capture what it holds with the skill learn before each compaction, and load the skills that name its folder.
metadata:
  furb-word: shelf.py
  furb-life: idled(); await followed()
---
Shelf keeps the learnings of a person with each chain of furb, as Shelf does in Pi.
- `followed()`, at the birth of each chain, loads each skill of `~/.agents/skills` whose metadata `github` names the
  organization, the repository or the branch of the folder of the chain, each after its parent. A jump plays no life
  word, and the kit compaction keeps the last load of each skill, so a skill stays loaded across a compaction.
- `choice()` takes the place of the choice of the kit compaction, since the kit plays after it: it loads the skill learn
  on the chain, asks the model of the chain to capture the chain from its own cache, checks that a commit of the session
  in `~/.agents` holds a line `captured until`, asks once again when none does, then asks what the compaction keeps.
  The acts that answer it stay out of the chain that the compaction makes.
- `idled()` compacts a chain that waits before the cache of its last reply ends: when `IDLE` seconds pass from the start
  of the last reply with no new reply, no word that runs and no choice that waits, and that reply read `IDLE_TOKENS` or
  more. Below `IDLE_TOKENS`, the next reply writes the cache again for less than a capture and a summary cost.
