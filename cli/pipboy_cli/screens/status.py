from rich.columns import Columns
from rich.text import Text
from rich.panel import Panel
from rich.console import Group

from ..render import (
    pipboy_progress_bar,
    pipboy_stat_line,
    pipboy_limb_display,
    pipboy_panel,
)
from ..ascii_art import VAULT_BOY_LARGE
from ..player import PipBoyState


def render_status(player: PipBoyState, width: int = 80):
    stats = player.stats

    # Header with HP/AP/RAD bars
    hp_bar = pipboy_progress_bar(stats.hp, stats.hp_max, "HP", width=30)
    ap_bar = pipboy_progress_bar(stats.ap, stats.ap_max, "AP", width=30)
    rad_bar = pipboy_progress_bar(
        stats.rads_max - stats.rads, stats.rads_max, "RAD", width=30
    )

    header_bars = Text("\n")
    header_bars.append(hp_bar)
    header_bars.append("\n")
    header_bars.append(ap_bar)
    header_bars.append("\n")
    header_bars.append(rad_bar)
    header_bars.append("\n")

    header = pipboy_panel(
        header_bars,
        title="VAULT-TEC PIP-BOY 3000 MK IV",
        subtitle=f"Player: {player.player_name}  |  Vault {player.vault_number}",
        padding=(1, 3),
    )

    # Sidebar with tabs and Vault Boy
    tabs_text = Text()
    tab_names = ["STATUS", "ITEMS", "DATA", "RADIO", "MAP", "QUESTS"]
    for i, name in enumerate(tab_names):
        style = "pipboy.tab_active" if i == 0 else "pipboy.tab_inactive"
        cursor = " <" if i == 0 else ""
        tabs_text.append(f"\n  {name}{cursor}\n", style=style)

    vault_boy = Text(VAULT_BOY_LARGE, style="pipboy.green_dim")
    sidebar = pipboy_panel(Text.assemble(tabs_text, "\n", vault_boy), padding=(1, 1))

    # Status effects
    effects_text = Text()
    for kind, effect in stats.status_effects:
        style_map = {
            "positive": "pipboy.effect_positive",
            "warning": "pipboy.effect_warning",
            "negative": "pipboy.effect_negative",
        }
        icon_map = {"positive": "[+]", "warning": "[!]", "negative": "[-]"}
        effects_text.append(f"  {icon_map[kind]} {effect}\n", style=style_map[kind])

    effects_panel = pipboy_panel(effects_text, title="STATUS EFFECTS", padding=(1, 2))

    # Vitals
    vitals_text = Text()
    vitals_text.append(pipboy_stat_line("LEVEL", stats.level))
    vitals_text.append("\n")
    vitals_text.append(pipboy_stat_line("XP", f"{stats.xp}/{stats.xp_next}"))
    vitals_text.append("\n")
    vitals_text.append(pipboy_stat_line("CAPS", stats.caps))
    vitals_text.append("\n")
    vitals_text.append(pipboy_stat_line("UPTIME", stats.uptime_str))
    vitals_text.append("\n")
    vitals_text.append(pipboy_stat_line("FUSION CORE", f"{stats.fusion_core}%"))
    vitals_text.append("\n")
    vitals_text.append(pipboy_stat_line("SETTLERS", stats.settlers))
    vitals_text.append("\n")
    if stats.core_temp is not None:
        vitals_text.append(pipboy_stat_line("CORE TEMP", f"{stats.core_temp:.1f}C"))
    vitals_panel = pipboy_panel(vitals_text, title="VITALS", padding=(1, 2))

    # Limb diagram
    limb_diagram = pipboy_limb_display(stats)
    limb_panel = pipboy_panel(limb_diagram, title="CONDITION", padding=(1, 2))

    # Body: sidebar + right content
    body = Columns([sidebar, Panel(
        Columns([limb_panel, effects_panel, vitals_panel], expand=True),
        border_style="pipboy.green_dim",
    )], expand=True)

    # Combine header + body
    return Group(header, body)
