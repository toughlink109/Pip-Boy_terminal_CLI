from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.layout import Layout
from rich.columns import Columns
from rich import box
from rich.align import Align
from rich.padding import Padding

from .theme import make_console


def pipboy_panel(content, title="", **kwargs):
    kwargs.setdefault("border_style", "pipboy.border")
    kwargs.setdefault("box", box.HEAVY)
    kwargs.setdefault("padding", (1, 2))
    if title:
        kwargs["title"] = Text(title, style="pipboy.title")
    return Panel(content, **kwargs)


def pipboy_header(text):
    return Text(text, style="pipboy.header")


def pipboy_progress_bar(value, max_val, label="", width=20):
    if max_val <= 0:
        max_val = 1
    ratio = min(value / max_val, 1.0)
    filled = int(ratio * width)
    empty = width - filled
    bar = "▓" * filled + "·" * empty
    full_style = "pipboy.bar_full" if ratio < 0.8 else "pipboy.bar_warning"

    t = Text()
    if label:
        t.append(f"{label}  ", style="pipboy.stat_label")
    t.append(bar, style=full_style)
    t.append(f"  {value}/{max_val}", style="pipboy.stat_value")
    return t


def pipboy_tabs(tabs, active_index):
    t = Text()
    for i, tab in enumerate(tabs):
        style = "pipboy.tab_active" if i == active_index else "pipboy.tab_inactive"
        prefix = "  " if i > 0 else " "
        suffix = "  "
        t.append(f"{prefix}{tab}{suffix}", style=style)
    return t


def pipboy_stat_line(label, value, unit=""):
    t = Text()
    t.append(label, style="pipboy.stat_label")
    t.append("  ", style="pipboy.divider")
    t.append(str(value), style="pipboy.stat_value")
    if unit:
        t.append(f" {unit}", style="pipboy.stat_unit")
    return t


def pipboy_limb_display(stats):
    head_pct = stats.limb_condition.get("head", 100)
    torso_pct = stats.limb_condition.get("torso", 100)
    larm_pct = stats.limb_condition.get("left_arm", 100)
    rarm_pct = stats.limb_condition.get("right_arm", 100)
    lleg_pct = stats.limb_condition.get("left_leg", 100)
    rleg_pct = stats.limb_condition.get("right_leg", 100)

    def limb_bar(pct):
        w = 10
        f = int(pct / 100 * w)
        return "▓" * f + "·" * (w - f)

    t = Text()
    t.append("        ______\n", style="pipboy.green")
    t.append(
        f"       /  O  O\\    HEAD  [{limb_bar(head_pct)}] {head_pct}%\n",
        style="pipboy.green",
    )
    t.append(
        f"      |   ^   |    TORSO [{limb_bar(torso_pct)}] {torso_pct}%\n",
        style="pipboy.green",
    )
    t.append(
        f"       \\ --- /     L.ARM [{limb_bar(larm_pct)}] {larm_pct}%\n",
        style="pipboy.green",
    )
    t.append(
        f"        |    |     R.ARM [{limb_bar(rarm_pct)}] {rarm_pct}%\n",
        style="pipboy.green",
    )
    t.append(
        f"       /|    |\\   L.LEG [{limb_bar(lleg_pct)}] {lleg_pct}%\n",
        style="pipboy.green",
    )
    t.append(
        f"      / |    | \\  R.LEG [{limb_bar(rleg_pct)}] {rleg_pct}%\n",
        style="pipboy.green",
    )
    t.append(f"    (__/    ____  )\n", style="pipboy.green")
    return t


def pipboy_footer(controls_text):
    return Text(controls_text, style="pipboy.footer")


def pipboy_screen(title, content, tabs_list, active_tab, footer_text):
    header = Text(f"\n  {title}\n", style="pipboy.title")
    tab_bar = pipboy_tabs(tabs_list, active_tab)
    body = Padding(content, (1, 2))
    footer = pipboy_footer(footer_text)

    layout = Layout()
    layout.split_column(
        Layout(header, size=3),
        Layout(tab_bar, size=1),
        Layout(body, ratio=1),
        Layout(footer, size=1),
    )
    return layout
