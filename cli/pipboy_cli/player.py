import os

from .stats import gather_system_stats, PipBoyStats


class PipBoyState:
    def __init__(self):
        self.vault_number = 101
        self.player_name = os.environ.get("USERNAME", "Vault Dweller")
        self.home_vault = 101
        self._stats: PipBoyStats | None = None

    def refresh(self):
        self._stats = gather_system_stats()
        return self._stats

    @property
    def stats(self):
        if self._stats is None:
            self.refresh()
        return self._stats
