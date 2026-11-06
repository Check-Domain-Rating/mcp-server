"""Adds the CheckDomainRating.com entry to awesome-remote-mcp-servers README.md, in alphabetical order under Marketing."""
import re
import sys

ENTRY = (
    "- [CheckDomainRating.com](https://checkdomainrating.com/en/domain-rating-mcp-server) `https://checkdomainrating.com/mcp`\n"
    "  [![CheckDomainRating.com MCP connector](https://glama.ai/mcp/connectors/io.github.Check-Domain-Rating/checkdomainrating/badges/score.svg)]"
    "(https://glama.ai/mcp/connectors/io.github.Check-Domain-Rating/checkdomainrating)\n"
    "  🔐 - The 0 to 100 rating of up to 100 domains in one call, refreshed monthly. A free account gets 25 calls a day.\n"
)

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
if "checkdomainrating.com/mcp" in text:
    sys.exit("already listed")
start = text.index('<a name="marketing"></a>')
end = text.index("\n### ", start)
section = text[start:end]
entries = list(re.finditer(r"^- \[([^\]]+)\]", section, re.M))
insert_at = end
for match in entries:
    if match.group(1).lower() > "checkdomainrating.com":
        insert_at = start + match.start()
        break
text = text[:insert_at] + ENTRY + text[insert_at:]
open(path, "w", encoding="utf-8").write(text)
print("added")
