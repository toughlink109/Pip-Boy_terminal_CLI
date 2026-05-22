import os
from pathlib import Path

from rich.text import Text
from rich.table import Table
from rich.console import Group
from rich.panel import Panel

from ..render import pipboy_panel, pipboy_progress_bar


def render_inventory(path: str = "."):
    target = Path(path).resolve()
    if not target.is_dir():
        return pipboy_panel(Text(f"ERROR: {path} is not a directory", style="pipboy.danger"))

    entries = []
    total_size = 0
    try:
        for entry in sorted(target.iterdir(), key=lambda e: (not e.is_dir(), e.name.lower())):
            try:
                if entry.is_file():
                    size = entry.stat().st_size
                    total_size += size
                    entries.append(("FILE", entry.name, size, entry))
                elif entry.is_dir():
                    entries.append(("DIR", entry.name + "/", 0, entry))
            except (OSError, PermissionError):
                entries.append(("ERR", entry.name + " [denied]", 0, entry))
    except PermissionError:
        return pipboy_panel(Text(f"ERROR: Permission denied reading {target}", style="pipboy.danger"))

    # Header
    current_path = Text(f"\n  LOCATION: {target}\n", style="pipboy.header")
    encumbrance = pipboy_progress_bar(total_size, max(1, total_size + 1024), "ENCUMBRANCE", width=20)

    header = pipboy_panel(Text.assemble(current_path, "\n", encumbrance), title="INVENTORY")

    # File table
    table = Table(border_style="pipboy.border", header_style="pipboy.stat_label", box=None, padding=(0, 2))
    table.add_column("NAME", style="pipboy.stat_value", no_wrap=True)
    table.add_column("WT", style="pipboy.stat_unit", justify="right")
    table.add_column("VAL", style="pipboy.stat_unit")

    for etype, name, size, _ in entries[:50]:
        if etype == "DIR":
            table.add_row(name, "--", "--")
        elif etype == "FILE":
            if size < 1024:
                wt = f"{size}B"
            elif size < 1024**2:
                wt = f"{size/1024:.1f}K"
            else:
                wt = f"{size/1024**2:.1f}M"
            table.add_row(name, wt, "--")
        else:
            table.add_row(name, "ERR", "ERR")

    if len(entries) > 50:
        table.add_row(f"... and {len(entries) - 50} more items", "", "")

    # Legend
    footer = Text('\n  [TAB] Back  [^v] Scroll  [ENTER] Open  [Q] Quit', style="pipboy.footer")

    return pipboy_panel(
        Group(header, "\n", table, "\n", footer), padding=(0, 1)
    )
