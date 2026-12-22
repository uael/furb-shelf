"""Shelf for furb: the learnings of a person with each chain, and a capture with the skill learn before each compaction, in the context of the chain itself."""

LEARNINGS = "~/.agents"

SKILLS = f"{LEARNINGS}/skills/"

CAPTURE = f"""Before this compaction, capture this chain with the skill learn, which this chain just loaded: follow its whole Capture, in as many words as it needs, with its step 4: remove with code, such as a def of a tool, the largest cost that repeated in this chain, and commit that change with the capture.
- The session id is the name of the folder of $TMPDIR, which is the scratch folder of this record: `basename "$TMPDIR"`.
- The chains of a record share this session: the span starts after the last act of this chain, or of a chain that it came from, that a line `captured until` of a commit of {LEARNINGS} for this session names, else at the start of the first of them. A compaction replaced the earlier part of this chain: with src = get(scope(acting()))[5], transcript(src) and turns(src) give the acts and the turns of the chain that it came from, and so on back.
- The line is captured until "<id of the last act of this chain before this prompt>", as captured until "bash75".
- Commit and push in {LEARNINGS} as learn says, and ask no one.
Then close this prompt with the hash of that commit. The choice of what the compaction keeps comes in a prompt of its own."""

RECAPTURE = f"""No commit of {LEARNINGS} for this session holds a line `captured until` since this compaction asked: finish the Capture of learn, commit and push it with that line, then close this prompt with the hash of the commit."""

CAPTURED = f"""git -C {LEARNINGS} log -1 --format=%H --all-match --grep="session $(basename "$TMPDIR")" --grep='^captured until '"""


def shelved(on=""):
  found = {}
  for line in read(SKILLS, HIDDEN, on).lines:
    if line.endswith("/"):
      try:
        text = read(SKILLS + line + "SKILL.md", HIDDEN, on).content
      except Refused:
        continue
      head, sep, _ = text.removeprefix("---\n").partition("\n---\n")
      head = head if text.startswith("---\n") and sep else ""
      parent = re.search(r"(?m)^  parent: (\S+)$", head)
      found[line[:-1]] = (re.findall(r"https://github\.com/\S+", head), parent[1] if parent else "")
  return found


async def followers(on=""):
  got = await bash("git remote get-url origin; git branch --show-current", show=HIDDEN, ok=True, on=on)
  lines = got.stdout.lines
  repo = re.search(r"github\.com[:/]([^/]+)/(.+?)(?:\.git)?/?$", lines[0] if lines else "")
  folder = re.search(r"/github\.com/([^/]+)", cwd(on))
  org = "https://github.com/" + (repo[1] if repo else folder[1] if folder else "")
  own = [org, f"{org}/{repo[2]}", f"{org}/{repo[2]}/tree/{lines[1] if len(lines) > 1 else ''}"] if repo else [org] * bool(folder)
  found, out = shelved(on), []

  def add(name, below):
    if name in found and name not in out and name not in below:
      add(found[name][1], [*below, name])
      out.append(name)

  for name, (links, _) in found.items():
    if set(links) & set(own):
      add(name, [])
  return out


async def followed(on=""):
  if names := await followers(on):
    debug(t"These skills name this folder. Load with skill(name), before you begin a task, each one that the task needs, and no other: {', '.join(names)}")


def choice(on=""):
  here = on or scope(acting())
  wrote = [to for a in transcript(here, "reply") if isinstance(peek(a[1]), tuple) and not operated(to := str(a[4]))]
  to = wrote[-1] if wrote else module(here)["actor"]

  def ear(id):
    def answer(name):
      while not over(name):
        yield {id, name}
      return peek(name)

    def head(got):
      return got.stdout.content.strip() if isinstance(got, Exit) else ""

    yield "started", id
    probe, learned = str(bash(CAPTURED, show=HIDDEN, ok=True, on=here)), str(skill("learn", on=here))
    before = head((yield from answer(probe)))
    yield from answer(learned)
    # A crossing starts this act again while the capture that it asked before can still be open on the chain.
    asked = [a[1] for a in transcript(here, "prompt") if a[5] == CAPTURE and not over(a[1])][-1:]
    for message in (CAPTURE, RECAPTURE):
      if isinstance((yield from answer(asked.pop() if asked else str(prompt(str, message, to=to, on=here)))), BaseException):
        break
      if head((yield from answer(str(bash(CAPTURED, show=HIDDEN, ok=True, on=here))))) not in ("", before):
        break
    yield "done", id, (yield from answer(str(prompt("tuple", briefed(here), to=to, on=here))))

  return act("choice", here, controlled(ear))

