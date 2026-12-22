from furb.engine import Act

async def followers(on: str = "") -> list[str]:
  """The names of the skills of ~/.agents/skills whose metadata github names the organization, the repository or the branch of the folder of the chain, each after its parent."""

async def followed(on: str = "") -> None:
  """followed tells the names that followers() gives, for the chain to load those that its task needs, and loads none; it is the life word of the kit."""

def choice(on: str = "") -> Act[tuple]:
  """choice takes the place of the choice of the kit compaction: it loads the skill learn, asks the model of the chain to capture the chain, or waits for the capture that is still open there, asks once again when no commit of the session in ~/.agents holds a new line captured until, then asks what the compaction keeps."""
