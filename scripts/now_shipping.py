"""Rewrite the "Now shipping" block of README.md with the latest pushed repos.

Runs daily in GitHub Actions (.github/workflows/now-shipping.yml).
Only the text between the two markers is replaced.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = os.environ.get("GH_USER", "OthmaneW37")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
COUNT = int(os.environ.get("NOW_COUNT", "5"))
START, END = "<!--NOW:START-->", "<!--NOW:END-->"

# Course exercises and the profile repo itself are not shown.
IGNORE = re.compile(r"^(OthmaneW37|AgentConvTP\d+(Tests)?|sentiment-app-solo|OthmaneMoussawi-.*)$", re.I)


def get(url: str):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": f"{USER}-profile"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def ago(iso: str, now: datetime) -> str:
    days = (now - datetime.fromisoformat(iso.replace("Z", "+00:00"))).days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 30:
        return f"{days} days ago"
    return f"{days // 30} mo ago"


def clean(msg: str) -> str:
    line = msg.strip().splitlines()[0] if msg.strip() else ""
    line = line.replace("|", "\\|").replace("<", "&lt;")
    return line if len(line) <= 72 else line[:69] + "…"


def build_rows(repos, last_commit, now):
    rows = []
    for r in repos:
        if r.get("fork") or r.get("archived") or r.get("private") or IGNORE.match(r["name"]):
            continue
        msg = last_commit(r["name"])
        rows.append(f"| [**{r['name']}**]({r['html_url']}) | {msg} | {ago(r['pushed_at'], now)} |")
        if len(rows) == COUNT:
            break
    return rows


def render(rows, now):
    head = ["| Repo | Last commit | When |", "|---|---|---|"]
    stamp = f"\n<sub>Auto-updated by GitHub Actions · {now:%Y-%m-%d}</sub>"
    return "\n".join(head + rows) + "\n" + stamp


def main():
    now = datetime.now(timezone.utc)
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed&type=owner")

    def last_commit(name):
        try:
            c = get(f"https://api.github.com/repos/{USER}/{name}/commits?per_page=1")
            return clean(c[0]["commit"]["message"]) if c else ""
        except Exception:
            return ""

    block = render(build_rows(repos, last_commit, now), now)
    readme = Path(__file__).resolve().parent.parent / "README.md"
    text = readme.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit("markers not found in README.md")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), f"{START}\n{block}\n{END}", text, flags=re.S)
    if new != text:
        readme.write_text(new, encoding="utf-8")
        print("README updated")
    else:
        print("no change")


if __name__ == "__main__":
    main()
