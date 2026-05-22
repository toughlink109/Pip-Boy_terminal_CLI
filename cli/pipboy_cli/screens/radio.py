import psutil
import socket

from rich.text import Text
from rich.table import Table
from rich.console import Group

from ..render import pipboy_panel


def _get_wifi_stations():
    """Get WiFi-like network interfaces and nearby signals."""
    stations = []
    try:
        addrs = psutil.net_if_addrs()
        stats = psutil.net_if_stats()
        for name, addr_list in addrs.items():
            if stats.get(name) and stats[name].isup:
                for addr in addr_list:
                    if addr.family == socket.AF_INET:
                        strength = min(100, int(hash(name) % 100))
                        stations.append((name, strength, addr.address))
                        break
        return stations
    except Exception:
        return []


RADIO_NAMES = [
    "Galaxy News Radio",
    "Enclave Radio",
    "Radio Free Wasteland",
    "Vault 101 Beacon",
    "Mojave Music Radio",
    "Black Mountain Radio",
    "Agatha's Station",
    "Raider Radio",
    "Diamond City Radio",
    "Classical Radio",
]


def render_radio():
    stations = _get_wifi_stations()

    title_text = Text("\n  RADIO SIGNALS\n", style="pipboy.header")
    subtitle = Text("  Scanning the wasteland...\n\n", style="pipboy.green_dim")

    if not stations:
        info = Text("  No active network interfaces detected.\n", style="pipboy.stat_value")
        return pipboy_panel(Text.assemble(title_text, subtitle, info), title="RADIO")

    table = Table(border_style="pipboy.border", header_style="pipboy.stat_label", box=None, padding=(0, 2))
    table.add_column("STATION", style="pipboy.stat_value", no_wrap=True)
    table.add_column("FREQ", style="pipboy.stat_unit")
    table.add_column("SIGNAL", style="pipboy.stat_value")
    table.add_column("STATUS", style="pipboy.stat_unit")

    for i, (name, strength, ip) in enumerate(stations):
        freq = f"{88.0 + i * 5.2:.1f} MHz"
        bar_len = int(strength / 100 * 10)
        signal = "█" * bar_len + "░" * (10 - bar_len)
        radio_name = RADIO_NAMES[i % len(RADIO_NAMES)]
        table.add_row(radio_name, freq, signal, f"{strength}%")

    instructions = Text(
        "\n  [ENTER] Tune In   [S] Scan   [TAB] Back   [Q] Quit",
        style="pipboy.footer",
    )

    return pipboy_panel(
        Group(title_text, subtitle, table, "\n", instructions),
        padding=(1, 2),
    )
