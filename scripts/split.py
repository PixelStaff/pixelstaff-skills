"""Publish one public GitHub repo per free skill: PixelStaff/pixelstaff-<slug>.

Usage: python3 scripts/split.py [slug ...]   (run from this repo; needs gh logged in)
Source of truth is skills/ here; refresh it from the catalog first.
shortcut: free skills only; paid skills/teams link to their pixelstaff.ai page instead.
"""
import json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORG = "PixelStaff"
SITE = "https://pixelstaff.ai"
# Connectors with no setup yet: coming_soon in PixelStaff catalog/connectors.json.
COMING_SOON = {"gmail", "linkedin", "linkedin-ads", "meta-social", "meta-ads", "threads", "google-ads", "google-drive",
               "google-calendar", "youtube", "mailchimp", "microsoft-ads", "notion", "pinterest", "quickbooks", "tiktok",
               "tiktok-ads", "x", "xero"}


def sh(*a, cwd=None, check=True):
    return subprocess.run(a, cwd=cwd, check=check, capture_output=True, text=True)


def connector(m):
    intro = f"\nThis skill can also use a hosted PixelStaff `{m}` connector (MCP) for live data. "
    status = f"Check a connector's status on [pixelstaff.ai]({SITE}) "
    if m in COMING_SOON:
        return f"{intro}It is **coming soon**, so there is no setup command yet. {status}before you rely on it.\n"
    return (f"{intro}Connectors are **coming soon or in testing**, and Amazon Ads cannot be connected yet. {status}"
            "before you rely on it. A connector that is in testing is added like this:\n\n"
            f"```sh\nclaude mcp add --transport http pixelstaff-{m} https://mcp.pixelstaff.ai/{m}/mcp\n```\n\n"
            "A hosted connector previews a change before it makes it. Ask your agent to check with you before it confirms.\n")


def readme(s):
    slug, repo = s["slug"], f"pixelstaff-{s['slug']}"
    mcp = "".join(connector(m) for m in s["requires_mcp"])
    page = f"{SITE}/skills/{slug}/?utm_source=github&utm_medium=repo&utm_campaign={slug}"
    return f"""# {s['title']}

{s['summary']}

A free agent skill from [PixelStaff]({page}). Works in Claude Code, Claude, Cursor, Codex and OpenBot.

## Install

Claude Code:

```sh
git clone https://github.com/{ORG}/{repo} ~/.claude/skills/{slug}
```

Then ask your agent for the job, for example: "{s['title']}".
{mcp}
## Or paste this into your agent

```text
Install the PixelStaff "{slug}" skill: clone https://github.com/{ORG}/{repo} into ~/.claude/skills/{slug}
(skip if it is already there).
Then read its SKILL.md and run it for me. Ask me before any change that writes, sends or spends.
```

## What your agent reads

[`SKILL.md`](SKILL.md) is the whole skill in plain text. Edit it to fit how you work.

More free skills: [pixelstaff-skills](https://github.com/{ORG}/pixelstaff-skills). Agent teams for every channel: [pixelstaff.ai]({page}).

MIT license.
"""


def publish(s):
    repo = f"pixelstaff-{s['slug']}"
    work = tempfile.mkdtemp()
    shutil.copytree(os.path.join(ROOT, "skills", s["slug"]), work, dirs_exist_ok=True)
    open(os.path.join(work, "README.md"), "w").write(readme(s))
    shutil.copy(os.path.join(ROOT, "LICENSE"), work)
    exists = sh("gh", "repo", "view", f"{ORG}/{repo}", check=False).returncode == 0
    sh("git", "init", "-q", "-b", "main", cwd=work)
    sh("git", "add", "-A", cwd=work)
    sh("git", "commit", "-qm", f"{s['title']}: free PixelStaff skill\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>", cwd=work)
    if exists:  # one-commit history: the skill is a snapshot of the catalog
        sh("git", "push", "-qf", f"https://github.com/{ORG}/{repo}.git", "main", cwd=work)
    else:
        sh("gh", "repo", "create", f"{ORG}/{repo}", "--public", "--source", ".", "--push",
           "--description", s["summary"][:350], "--homepage", f"{SITE}/skills/{s['slug']}/", cwd=work)
        sh("gh", "repo", "edit", f"{ORG}/{repo}", "--add-topic", "claude-skills,agent-skills,claude-code,ai-agents,marketing", check=False)
    shutil.rmtree(work)
    return ("updated" if exists else "created"), f"https://github.com/{ORG}/{repo}"


if __name__ == "__main__":
    want = set(sys.argv[1:])
    for s in json.load(open(os.path.join(ROOT, "skills.json"))):
        if not want or s["slug"] in want:
            print(*publish(s))
