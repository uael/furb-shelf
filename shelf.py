"""Shelf for furb: the learnings of a person with each chain, and a capture with the skill learn before each compaction, in the context of the chain itself."""

LEARNINGS = "~/.agents"

SKILLS = f"{LEARNINGS}/skills/"

CAPTURE = f"""Before this compaction, capture this chain with the skill learn, which this chain just loaded: follow its Capture, in as many words as it needs.
- The session id is the name of the folder of $TMPDIR, which is the scratch folder of this record: `basename "$TMPDIR"`.
- The span starts after the act that the line `captured until` of the last commit of {LEARNINGS} for this session names, else at the start of the record. A compaction replaced the earlier part of this chain: with src = get(scope(acting()))[5], transcript(src) and turns(src) give the acts and the turns of the chain that it came from, and so on back.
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
  for name in await followers(on):
    await skill(name, on=on)


def choice(on=""):
  here = on or scope(acting())
  wrote = [str(a[4]) for a in transcript(here, "reply") if isinstance(peek(a[1]), tuple) and not operated(str(a[4]))]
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
    for message in (CAPTURE, RECAPTURE):
      if isinstance((yield from answer(str(prompt(str, message, to=to, on=here)))), BaseException):
        break
      if head((yield from answer(str(bash(CAPTURED, show=HIDDEN, ok=True, on=here))))) not in ("", before):
        break
    yield "done", id, (yield from answer(str(prompt("tuple", BRIEF, to=to, on=here))))

  return act("choice", here, controlled(ear))


IDLE = 270
IDLE_TOKENS = 150_000


def idled(on=""):
  def ear(id):
    yield "started", id
    last, timer, pending, before = "", "", "", set()
    while True:
      match (yield {id, (here := scope(id))} | {x for x in (timer, pending) if x}):
        case ("reply", about, *_) if question(("reply", about)) and scope(about) == here and not pending:
          last, timer = about, str(wait(IDLE, here, on=here))
        case ("done", about, *_) if about == timer:
          timer = ""
          match peek(last):
            case (_, _, (int() as tokens, *_), _) if tokens >= IDLE_TOKENS and not any(
              not over(x[1]) for kind in ("reply", "run", "jump", "choice") for x in transcript(here, kind)[-20:]
            ):
              before = {x[1] for x in transcript(here) if question(x)}
              pending = str(choice(on=here))
        case ("done", about, _, value) if about == pending:
          pending = ""
          match value:
            case ([*listed], str() as summary):
              ids = [i for i in listed if isinstance(i, str) and scope(i)]
              kept = before
              compact([lambda acts: take(*ids, *[a[1] for a in acts if a[1] not in kept and not under(a[1], about)])(acts), latest()], summary.strip(), here)

  return act("idled", on, controlled(ear))
