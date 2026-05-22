import json
import os
import subprocess
from pathlib import Path

from rich.text import Text

from ..render import pipboy_panel


QUESTS_FILE = ".pipboy-quests.json"


def _get_git_branch():
    try:
        result = subprocess.run(
            ["git", "branch", "--show-current"],
            capture_output=True, text=True, timeout=3
        )
        return result.stdout.strip() or None
    except Exception:
        return None


def _get_git_commits(num=5):
    try:
        result = subprocess.run(
            ["git", "log", f"--oneline", f"-{num}"],
            capture_output=True, text=True, timeout=3,
        )
        lines = result.stdout.strip().split("\n")
        return [line.strip() for line in lines if line.strip()]
    except Exception:
        return []


def _get_local_quests(cwd: str):
    quests_path = Path(cwd) / QUESTS_FILE
    if quests_path.exists():
        try:
            with open(quests_path) as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return None


def render_quests():
    cwd = os.getcwd()
    branch = _get_git_branch()

    header = Text()
    if branch:
        header.append(f"\n  CURRENT MISSION: {branch}\n", style="pipboy.header")
    else:
        header.append("\n  QUEST LOG\n", style="pipboy.header")

    # Try local quests file first
    local_quests = _get_local_quests(cwd)
    if local_quests:
        content = Text()
        for q in local_quests:
            status_icon = "[✓]" if q.get("done") else "[○]"
            style = "pipboy.effect_positive" if q.get("done") else "pipboy.stat_value"
            reward = f"  Reward: {q.get('reward', 'XP')}" if q.get("reward") else ""
            content.append(f"  {status_icon} {q['title']}{reward}\n", style=style)
            if q.get("desc"):
                content.append(f"       {q['desc']}\n", style="pipboy.green_dim")
        body = content
    elif branch:
        # Git repo: show recent commits as quests
        commits = _get_git_commits()
        content = Text()
        content.append("  ACTIVE QUESTS:\n\n", style="pipboy.header")
        for i, commit in enumerate(commits):
            icon = "[○]" if i == 0 else "[·]"
            style = "pipboy.stat_value" if i == 0 else "pipboy.green_dim"
            content.append(f"  {icon} {commit}\n", style=style)
        content.append(
            "\n  [HINT] Create a .pipboy-quests.json file for custom quests.",
            style="pipboy.green_dim",
        )
        body = content
    else:
        body = Text("\n  No quest data found.\n\n  Create a .pipboy-quests.json file:\n"
                     '  [{"title": "My Quest", "desc": "...", "done": false}]\n',
                     style="pipboy.stat_value")

    instructions = Text("\n  [TAB] Back   [Q] Quit", style="pipboy.footer")

    return pipboy_panel(Text.assemble(header, "\n", body, "\n", instructions), padding=(1, 2))
