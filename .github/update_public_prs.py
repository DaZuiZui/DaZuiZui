import html
import json
from pathlib import Path
import re
import subprocess
from datetime import datetime
from zoneinfo import ZoneInfo


LIMIT = 5
TIME_ZONE = ZoneInfo("Asia/Hong_Kong")
START = "<!-- public-prs:start -->"
END = "<!-- public-prs:end -->"
QUERY = """
query($after: String) {
  search(
    query: "author:DaZuiZui is:pr is:merged is:public sort:updated-desc"
    type: ISSUE, first: 25, after: $after
  ) {
    nodes {
      ... on PullRequest {
        title number url mergedAt updatedAt
        repository { nameWithOwner visibility }
      }
    }
    pageInfo { hasNextPage endCursor }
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
        page = json.loads(subprocess.check_output(command))["data"]["search"]
        for pr in page["nodes"]:
            if pr["repository"]["visibility"] == "PUBLIC" and pr["mergedAt"]:
                results[pr["url"]] = pr

        latest = sorted(
            results.values(), key=lambda pr: (pr["mergedAt"], pr["url"]), reverse=True
        )[:LIMIT]
        if not page["pageInfo"]["hasNextPage"]:
            return latest
        # A PR can't have been merged later than its last update.
        if len(latest) == LIMIT and page["nodes"][-1]["updatedAt"] < latest[-1]["mergedAt"]:
            return latest
        cursor = page["pageInfo"]["endCursor"]


def render(prs):
    rows = ["| Merged | Pull request | Title |", "| --- | --- | --- |"]
    for pr in prs:
        merged = datetime.fromisoformat(pr["mergedAt"].replace("Z", "+00:00"))
        date = merged.astimezone(TIME_ZONE).date()
        label = f'{pr["repository"]["nameWithOwner"]}#{pr["number"]}'
        title = html.escape(" ".join(pr["title"].split()), quote=False)
        title = re.sub(r"([\\`*_\[\]|~])", r"\\\1", title)
        rows.append(f'| {date} | [{label}]({pr["url"]}) | {title} |')
    return "\n".join(rows)


def main():
    readme = Path("README.md")
    text = readme.read_text(encoding="utf-8")
    before, section = text.split(START)
    _, after = section.split(END)
    prs = latest_prs()
    if not prs:
        raise RuntimeError("GitHub returned no public merged PRs")

    # Monthly verification keeps the schedule active during long gaps between merges.
    month = datetime.now(TIME_ZONE).strftime("%Y-%m")
    content = f"\n\n{render(prs)}\n\n<!-- Public PRs verified {month} -->\n"
    updated = before + START + content + END + after
    if text != updated:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
