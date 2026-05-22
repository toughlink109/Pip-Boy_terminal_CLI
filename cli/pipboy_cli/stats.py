from dataclasses import dataclass, field
from typing import Optional
import psutil
import time
import platform


@dataclass
class PipBoyStats:
    hp: int = 100
    hp_max: int = 100
    ap: int = 100
    ap_max: int = 100
    rads: int = 0
    rads_max: int = 100
    level: int = 1
    xp: int = 0
    xp_next: int = 100
    fusion_core: int = 100
    signal_strength: int = 0
    settlers: int = 0
    core_temp: Optional[float] = None
    limb_condition: dict = field(default_factory=dict)
    status_effects: list = field(default_factory=list)
    uptime_str: str = "0h 0m"
    os_name: str = ""
    hostname: str = ""
    caps: int = 0


def gather_system_stats() -> PipBoyStats:
    stats = PipBoyStats()

    # OS info
    stats.os_name = platform.system()
    stats.hostname = platform.node()

    # CPU -> HP
    cpu_percent = psutil.cpu_percent(interval=0.1)
    stats.hp = max(0, min(100, int((1 - cpu_percent / 100) * 100)))
    stats.hp_max = 100

    # Memory -> AP
    mem = psutil.virtual_memory()
    stats.ap = max(0, min(100, int(mem.available / mem.total * 100)))
    stats.ap_max = 100

    # Disk -> RAD
    disk = psutil.disk_usage("/")
    stats.rads = max(0, min(100, int(disk.percent)))
    stats.rads_max = 100

    # Uptime -> XP / Level
    uptime_seconds = time.time() - psutil.boot_time()
    uptime_hours = uptime_seconds / 3600
    stats.level = max(1, int(uptime_hours / 4) + 1)
    stats.xp = int(uptime_hours * 10) % 100
    stats.xp_next = 100

    days = int(uptime_seconds // 86400)
    hours = int((uptime_seconds % 86400) // 3600)
    minutes = int((uptime_seconds % 3600) // 60)
    if days > 0:
        stats.uptime_str = f"{days}d {hours}h {minutes}m"
    else:
        stats.uptime_str = f"{hours}h {minutes}m"

    # Battery -> Fusion Core
    if psutil.sensors_battery():
        battery = psutil.sensors_battery()
        stats.fusion_core = int(battery.percent)
    else:
        stats.fusion_core = 100

    # Network -> Signal Strength
    net_io = psutil.net_io_counters()
    stats.signal_strength = min(100, int(net_io.bytes_sent % 100))

    # Process count -> Settlers
    stats.settlers = len(psutil.pids())

    # CPU temperature -> Core Temperature
    try:
        temps = psutil.sensors_temperatures()
        for name, entries in temps.items():
            if entries:
                stats.core_temp = entries[0].current
                break
    except Exception:
        stats.core_temp = None

    # Limb condition (derived from CPU per-core)
    per_cpu = psutil.cpu_percent(interval=0.1, percpu=True)
    limb_names = ["head", "torso", "left_arm", "right_arm", "left_leg", "right_leg"]
    for i, limb in enumerate(limb_names):
        if i < len(per_cpu):
            stats.limb_condition[limb] = max(0, 100 - int(per_cpu[i]))
        else:
            stats.limb_condition[limb] = 100

    # Status effects
    effects = []
    if uptime_hours < 8:
        effects.append(("positive", "Well Rested"))
    if disk.percent > 80:
        effects.append(("warning", f"Encumbered (Disk: {disk.percent}%)"))
    if mem.percent > 90:
        effects.append(("negative", "Radiation Poisoning (Low Memory)"))
    if stats.core_temp and stats.core_temp > 80:
        effects.append(("negative", "Overheating"))
    if cpu_percent > 80:
        effects.append(("warning", "High CPU Load"))
    stats.status_effects = effects if effects else [("positive", "Nominal")]

    # Caps (random-ish derived value for flavor)
    stats.caps = int((disk.total // (1024**3)) * (100 - disk.percent))

    return stats
