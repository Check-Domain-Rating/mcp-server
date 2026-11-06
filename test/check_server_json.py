"""Checks server.json and the README against the listing rules before publishing."""
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
server = json.loads((root / "server.json").read_text())
problems = []

if not server["name"].startswith("io.github.Check-Domain-Rating/"):
    problems.append("name must sit in the io.github.Check-Domain-Rating namespace")
if len(server["description"]) > 100:
    problems.append("description is over 100 characters")
if not re.fullmatch(r"\d+\.\d+\.\d+", server["version"]):
    problems.append("version must look like 1.0.0")
remotes = server.get("remotes", [])
if remotes != [{"type": "streamable-http", "url": "https://checkdomainrating.com/mcp"}]:
    problems.append("remotes must point at https://checkdomainrating.com/mcp")

banned = [r"\bDR\b", r"\bDA\b", "Domain Authority", "Domain Rating", "—", "crawler", "alternative to"]
for path in ["README.md", "server.json"]:
    text = (root / path).read_text()
    for pattern in banned:
        if re.search(pattern, text):
            problems.append(f"{path} contains a banned phrase: {pattern}")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print("server.json and README.md pass")
