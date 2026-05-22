from rich.theme import Theme
from rich.console import Console

PIPBOY_STYLES = {
    "pipboy.green": "bold #1AFF1A",
    "pipboy.green_dim": "#0A5E0A",
    "pipboy.green_bright": "bold #20FF20",
    "pipboy.bg": "on #0D1F0D",
    "pipboy.warning": "#FFB000",
    "pipboy.danger": "bold #FF3333",
    "pipboy.info": "italic #22CC22",
    "pipboy.border": "#1AFF1A",
    "pipboy.title": "bold reverse #1AFF1A on #0A280A",
    "pipboy.header": "bold underline #1AFF1A",
    "pipboy.stat_label": "#0F8F0F",
    "pipboy.stat_value": "bold #1AFF1A",
    "pipboy.stat_unit": "#0A5E0A",
    "pipboy.divider": "#0A5E0A",
    "pipboy.selected": "reverse #1AFF1A on #0F4F0F",
    "pipboy.tab_active": "bold reverse #1AFF1A on #0D5E0D",
    "pipboy.tab_inactive": "#0A5E0A",
    "pipboy.bar_full": "#1AFF1A",
    "pipboy.bar_empty": "#0A280A",
    "pipboy.bar_warning": "#22CC22",
    "pipboy.body": "#1AFF1A on #0D1F0D",
    "pipboy.footer": "#0F8F0F on #0A280A",
    "pipboy.effect_positive": "#1AFF1A",
    "pipboy.effect_warning": "#FFB000",
    "pipboy.effect_negative": "#FF3333",
}

pipboy_theme = Theme(PIPBOY_STYLES)


def make_console(*args, **kwargs):
    return Console(theme=pipboy_theme, *args, **kwargs)
