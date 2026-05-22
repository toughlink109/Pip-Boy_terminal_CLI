import psutil
import platform
from rich.text import Text
from rich.table import Table
from rich.columns import Columns
from rich.panel import Panel
from rich.console import Group

from ..render import pipboy_panel
from ..player import PipBoyState


def render_data(player: PipBoyState):
    stats = player.stats

    # System info panel
    sys_text = Text()
    sys_text.append(f"  OS:        {stats.os_name}\n", style="pipboy.stat_value")
    sys_text.append(f"  Hostname:  {stats.hostname}\n", style="pipboy.stat_value")
    sys_text.append(f"  Platform:  {platform.platform()}\n", style="pipboy.stat_value")
    sys_text.append(f"  Processor: {platform.processor()}\n", style="pipboy.stat_value")
    sys_text.append(f"  Uptime:    {stats.uptime_str}\n", style="pipboy.stat_value")

    sys_panel = pipboy_panel(sys_text, title="SYSTEM INFORMATION", padding=(1, 2))

    # Top processes table
    proc_table = Table(
        border_style="pipboy.border",
        header_style="pipboy.stat_label",
        box=None,
        padding=(0, 1),
        title="ACTIVE PROCESSES (TOP 10)",
        title_style="pipboy.header",
    )
    proc_table.add_column("PID", style="pipboy.stat_unit", justify="right", width=7)
    proc_table.add_column("NAME", style="pipboy.stat_value", no_wrap=True)
    proc_table.add_column("CPU%", style="pipboy.stat_unit", justify="right")
    proc_table.add_column("MEM%", style="pipboy.stat_unit", justify="right")

    try:
        for proc in sorted(psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]), key=lambda p: p.info["cpu_percent"] or 0, reverse=True)[:10]:
            pid = proc.info["pid"]
            name = proc.info["name"] or "?"
            cpu = proc.info["cpu_percent"] or 0
            mem = proc.info["memory_percent"] or 0
            proc_table.add_row(str(pid), name, f"{cpu:.1f}", f"{mem:.1f}")
    except Exception:
        proc_table.add_row("--", "Unable to read processes", "--", "--")

    # Memory details
    mem = psutil.virtual_memory()
    mem_text = Text()
    total_gb = mem.total / (1024**3)
    avail_gb = mem.available / (1024**3)
    used_gb = (mem.total - mem.available) / (1024**3)
    mem_text.append(f"  Total:  {total_gb:.1f} GB\n", style="pipboy.stat_value")
    mem_text.append(f"  Used:   {used_gb:.1f} GB\n", style="pipboy.stat_value")
    mem_text.append(f"  Avail:  {avail_gb:.1f} GB\n", style="pipboy.stat_value")

    mem_panel = pipboy_panel(mem_text, title="MEMORY", padding=(1, 2))

    # Disk details
    disk = psutil.disk_usage("/")
    disk_text = Text()
    total_db = disk.total / (1024**3)
    used_db = disk.used / (1024**3)
    free_db = disk.free / (1024**3)
    disk_text.append(f"  Total:  {total_db:.1f} GB\n", style="pipboy.stat_value")
    disk_text.append(f"  Used:   {used_db:.1f} GB\n", style="pipboy.stat_value")
    disk_text.append(f"  Free:   {free_db:.1f} GB\n", style="pipboy.stat_value")

    disk_panel = pipboy_panel(disk_text, title="STORAGE", padding=(1, 2))

    bottom = Columns([mem_panel, disk_panel], expand=True)

    return pipboy_panel(Group(sys_panel, proc_table, bottom), padding=(1, 1))
