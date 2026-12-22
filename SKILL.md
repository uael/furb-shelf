---
name: shelf
description: Keeps the learnings of a person with each chain of furb. Use when a chain must capture what it holds with the skill learn before each compaction, and know the skills that name its folder.
---
Shelf keeps the learnings of a person with each chain of furb, as Shelf does in Pi.
- `followed()`, at the birth of each chain, tells the name of each skill of `~/.agents/skills` whose metadata `github`
  names the organization, the repository or the branch of the folder of the chain, each after its parent. It loads none,
  since each reply of a chain reads again each skill that the chain loaded: the chain loads those that its task needs.
  A jump plays no life word, and the kit compaction keeps the last load of each skill, so a skill stays loaded across a
  compaction.
- `choice()` takes the place of the choice of the kit compaction, since the kit plays after it: it loads the skill learn
  on the chain, asks the model of the chain to capture the chain from its own cache, checks that a commit of the session
  in `~/.agents` holds a line `captured until`, asks once again when none does, then asks what the compaction keeps.
  The acts that answer it stay out of the chain that the compaction makes.
