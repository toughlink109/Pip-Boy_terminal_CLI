import os
from pathlib import Path

from rich.text import Text
from rich.tree import Tree
from rich.console import Group

from ..render import pipboy_panel


def render_map(path: str = ".", depth: int = 2):
    target = Path(path).resolve()
    if not target.is_dir():
        return pipboy_panel(Text(f"ERROR: {path} is not a directory", style="pipboy.danger"))

    tree = Tree(
        Text(f"[{target.name}]", style="pipboy.stat_value"),
        guide_style="pipboy.green_dim",
    )

    def add_branch(node, current_path: Path, current_depth: int):
        if current_depth > depth:
            return
        try:
            entries = sorted(current_path.iterdir(), key=lambda e: e.name.lower())
        except (OSError, PermissionError):
            node.add(Text("[ACCESS DENIED]", style="pipboy.danger"))
            return

        dirs = [e for e in entries if e.is_dir()]
        files = [e for e in entries if e.is_file()]

        for d in dirs[:15]:
            branch = node.add(Text(f"{d.name}/", style="pipboy.stat_value"))
            add_branch(branch, d, current_depth + 1)

        for f in files[:15]:
            try:
                size = f.stat().st_size
                if size < 1024:
                    label = f"{f.name} ({size}B)"
                elif size < 1024**2:
                    label = f"{f.name} ({size/1024:.1f}K)"
                else:
                    label = f"{f.name} ({size/1024**2:.1f}M)"
            except (OSError, PermissionError):
                label = f"{f.name} (??)"
            node.add(Text(label, style="pipboy.green_dim"))

        if len(dirs) > 15:
            node.add(Text(f"... {len(dirs) - 15} more directories", style="pipboy.green_dim"))
        if len(files) > 15:
            node.add(Text(f"... {len(files) - 15} more files", style="pipboy.green_dim"))

    add_branch(tree, target, 0)

    header = Text(f"\n  WASTELAND MAP: {target}\n", style="pipboy.header")
    footer = Text("\n  [TAB] Back   [ENTER] Descend   [Q] Quit", style="pipboy.footer")

    return pipboy_panel(Group(header, "\n", tree, "\n", footer), padding=(1, 2))
