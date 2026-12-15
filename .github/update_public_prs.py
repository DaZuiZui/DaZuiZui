import html
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


TIME_ZONE = ZoneInfo("Asia/Hong_Kong")
START = "<!-- public-prs:start -->"
END = "<!-- public-prs:end -->"
QUERY = """
query($search: String!, $after: String) {
  search(query: $search, type: ISSUE, first: 100, after: $after) {
    nodes {
      ... on PullRequest {
        title number url mergedAt
        repository { nameWithOwner visibility }
      }
    }
    pageInfo { hasNextPage endCursor }
  }
}
"""


def latest_prs(now):
    start = (now - timedelta(days=2)).replace(hour=0, minute=0, second=0, microsecond=0)
    since = start.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    search = f"author:DaZuiZui is:pr is:merged is:public merged:>={since}"
    results = {}
    cursor = None
    while True:
        command = ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"search={search}"]
        if cursor:
            command.extend(["-f", f"after={cursor}"])
        page = json.loads(subprocess.check_output(command))["data"]["search"]
        for pr in page["nodes"]:
            if pr["repository"]["visibility"] == "PUBLIC" and pr["mergedAt"] >= since:
                results[pr["url"]] = pr

        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]

    return sorted(results.values(), key=lambda pr: (pr["mergedAt"], pr["url"]), reverse=True)


def render(prs):
    if not prs:
        return "No public pull requests merged in the last three days."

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
    prs = latest_prs(now)

    # Monthly verification keeps the schedule active during long gaps between merges.
    month = now.strftime("%Y-%m")
    content = f"\n\n{render(prs)}\n\n<!-- Public PRs verified {month} -->\n"
    updated = before + START + content + END + after
    if text != updated:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
