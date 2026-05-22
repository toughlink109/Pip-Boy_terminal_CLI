import os
import sys

# Ensure UTF-8 output on Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import typer
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.align import Align
from rich.layout import Layout

from .theme import make_console
from .player import PipBoyState
from .ascii_art import VAULT_BOY_LARGE, PIPBOY_HEADER

app = typer.Typer(
    name="pipboy",
    help="Pip-Boy 3000 Terminal Interface - Vault-Tec Edition",
    rich_markup_mode="rich",
)

player = PipBoyState()
console = make_console()


def _render_screen(screen_name: str, *args, **kwargs):
    """Render a single screen and return the renderable."""
    player.refresh()

    if screen_name == "status":
        from .screens.status import render_status
        return render_status(player, console.width)
    elif screen_name == "inventory":
        from .screens.inventory import render_inventory
        path = args[0] if args else "."
        return render_inventory(path)
    elif screen_name == "data":
        from .screens.data import render_data
        return render_data(player)
    elif screen_name == "radio":
        from .screens.radio import render_radio
        return render_radio()
    elif screen_name == "map":
        from .screens.map import render_map
        path = args[0] if args else "."
        return render_map(path)
    elif screen_name == "quests":
        from .screens.quests import render_quests
        return render_quests()
    return None


def _print_screen(screen_name, *args, **kwargs):
    """Print a screen and exit."""
    renderable = _render_screen(screen_name, *args, **kwargs)
    if renderable:
        console.print(renderable)
    else:
        console.print(f"[pipboy.danger]Unknown screen: {screen_name}")


# --- Command-mode subcommands ---

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """Launch the interactive Pip-Boy dashboard or run a subcommand."""
    if ctx.invoked_subcommand is None:
        interactive_dashboard()


@app.command()
def status():
    """Display the STATUS dashboard (system vitals)."""
    _print_screen("status")


@app.command()
def inv(path: str = typer.Argument(".", help="Directory to browse")):
    """Browse files as Pip-Boy ITEMS."""
    _print_screen("inventory", path)


@app.command()
def data():
    """Display system information (DATA holotape)."""
    _print_screen("data")


@app.command()
def radio():
    """Scan for radio signals (WiFi networks)."""
    _print_screen("radio")


@app.command()
def map(path: str = typer.Argument(".", help="Directory to map")):
    """Display directory tree as wasteland MAP."""
    _print_screen("map", path)


@app.command()
def quests():
    """Show active quests (git log / todo list)."""
    _print_screen("quests")


@app.command()
def ascii():
    """Display Vault Boy ASCII art."""
    console.print(Text(VAULT_BOY_LARGE, style="pipboy.green"))
    console.print(Text("  Vault-Tec Pip-Boy 3000 MK IV", style="pipboy.title"))
    console.print(Text("  \"Prepare for the Future\"", style="pipboy.green_dim"))


# --- Interactive dashboard ---

def interactive_dashboard():
    """Full-screen interactive mode with prompt_toolkit."""
    os.system("")  # Enable ANSI on Windows

    try:
        from prompt_toolkit import PromptSession
        from prompt_toolkit.keys import Keys
        from prompt_toolkit.key_binding import KeyBindings
        from prompt_toolkit.application import run_in_terminal

        bindings = KeyBindings()
        current_tab = [0]  # mutable for closure
        tab_names = ["STATUS", "ITEMS", "DATA", "RADIO", "MAP", "QUESTS"]

        @bindings.add("tab")
        def _next_tab(event):
            current_tab[0] = (current_tab[0] + 1) % len(tab_names)

        @bindings.add("s-tab")
        def _prev_tab(event):
            current_tab[0] = (current_tab[0] - 1) % len(tab_names)

        @bindings.add("q")
        @bindings.add("Q")
        @bindings.add("escape")
        def _quit(event):
            event.app.exit()

        @bindings.add("r")
        @bindings.add("R")
        def _refresh(event):
            player.refresh()

        session = PromptSession(key_bindings=bindings)

        console.clear()
        while True:
            tab = tab_names[current_tab[0]]
            player.refresh()

            screen_map = {
                "STATUS": ("status",),
                "ITEMS": ("inventory", "."),
                "DATA": ("data",),
                "RADIO": ("radio",),
                "MAP": ("map", "."),
                "QUESTS": ("quests",),
            }

            args = screen_map[tab]
            renderable = _render_screen(*args)
            console.clear()

            # Build the title bar
            title = Text()
            title.append("  PIP-BOY 3000", style="pipboy.title")
            title.append(f"  |  {tab}", style="pipboy.tab_active")
            title.append(
                f"  |  {player.stats.hp}HP {player.stats.ap}AP",
                style="pipboy.stat_unit",
            )
            console.print(Panel(title, border_style="pipboy.border", padding=(0, 1)))

            if renderable:
                from rich.padding import Padding
                console.print(Padding(renderable, (0, 1)))

            # Footer
            footer = Text(
                "  [Tab] Next  [Shift+Tab] Prev  [R] Refresh  [Q] Quit",
                style="pipboy.footer",
            )
            console.print(Panel(footer, border_style="pipboy.border", padding=(0, 1)))

            try:
                session.prompt(
                    "",
                    # Don't show the prompt text itself
                    default="",
                )
            except (EOFError, KeyboardInterrupt):
                break

    except ImportError:
        # Fallback: no prompt_toolkit - print all screens and exit
        console.print(
            Text("prompt_toolkit not found. Run: pip install prompt_toolkit", style="pipboy.warning")
        )
        for tab_name in ["STATUS", "ITEMS", "DATA", "RADIO", "MAP", "QUESTS"]:
            console.clear()
            screen_map = {
                "STATUS": ("status",),
                "ITEMS": ("inventory", "."),
                "DATA": ("data",),
                "RADIO": ("radio",),
                "MAP": ("map", "."),
                "QUESTS": ("quests",),
            }
            args = screen_map[tab_name]
            renderable = _render_screen(*args)
            title = Text(f"  PIP-BOY 3000  |  {tab_name}", style="pipboy.title")
            console.print(Panel(title, border_style="pipboy.border"))
            if renderable:
                from rich.padding import Padding
                console.print(Padding(renderable, 1))
            console.print(
                Text("  [Press Enter for next screen...]", style="pipboy.footer")
            )
            try:
                input()
            except (EOFError, KeyboardInterrupt):
                break


if __name__ == "__main__":
    app()
