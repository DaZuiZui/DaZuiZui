import html
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


TIME_ZONE = ZoneInfo("Asia/Hong_Kong")
LIMIT = 15
START = "<!-- public-prs:start -->"
END = "<!-- public-prs:end -->"
QUERY = """
query($after: String) {
  user(login: "DaZuiZui") {
    pullRequests(first: 50, after: $after, states: [MERGED],
                 orderBy: {field: UPDATED_AT, direction: DESC}) {
      nodes {
        title number url mergedAt updatedAt
        repository { nameWithOwner visibility }
      }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""


def latest_prs():
    results = {}
    cursor = None
    while True:
        command = ["gh", "api", "graphql", "-f", f"query={QUERY}"]
        if cursor:
            command.extend(["-f", f"after={cursor}"])
        page = json.loads(subprocess.check_output(command))["data"]["user"]["pullRequests"]
        for pr in page["nodes"]:
            if pr["repository"]["visibility"] == "PUBLIC":
                results[pr["url"]] = pr

        latest = sorted(
            results.values(), key=lambda pr: (pr["mergedAt"], pr["url"]), reverse=True
        )[:LIMIT]
        if not page["pageInfo"]["hasNextPage"]:
            return latest
        # Each PR's updatedAt bounds its mergedAt, so older pages can now be skipped.
        if len(latest) == LIMIT and page["nodes"][-1]["updatedAt"] < latest[-1]["mergedAt"]:
            return latest
        cursor = page["pageInfo"]["endCursor"]


def render(prs):
    if not prs:
        return "No merged public pull requests yet."

    by_date = {}
    for pr in prs:
        merged = datetime.fromisoformat(pr["mergedAt"].replace("Z", "+00:00"))
        date = merged.astimezone(TIME_ZONE).date()
        label = f'{pr["repository"]["nameWithOwner"]}#{pr["number"]}'
        title = html.escape(" ".join(pr["title"].split()), quote=False)
        title = re.sub(r"([\\`*_\[\]~])", r"\\\1", title)
        by_date.setdefault(date, []).append(f'- [{label}]({pr["url"]}) · {title}')

    sections = []
    for date, entries in by_date.items():
        sections.append(f"**{date}**\n\n" + "\n".join(entries))
    return "\n\n".join(sections)


def main():
    readme = Path("README.md")
    text = readme.read_text(encoding="utf-8")
    before, section = text.split(START)
    _, after = section.split(END)
    now = datetime.now(TIME_ZONE)
    prs = latest_prs()

    # Monthly verification keeps the schedule active during long gaps between merges.
    month = now.strftime("%Y-%m")
    content = f"\n\n{render(prs)}\n\n<!-- Public PRs verified {month} -->\n"
    updated = before + START + content + END + after
    if text != updated:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
