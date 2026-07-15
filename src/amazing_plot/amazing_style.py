"""
Модуль для установки стилей отрисовки графиков

Автор: Юрий Бабкин

Дата: 2026-02-11 18:10
"""

import numpy as np
import matplotlib.pyplot as plt
from cycler import cycler


FIG_SIZE = (14, 10)

# --- Глобальные константы цветов ---

COLOR_BLACK = "#000000"
COLOR_GRAY = "#808080"
COLOR_WHITE = "#FFFFFF"

# --- Палитры цветов для графиков ---

colors_blue = [
    "#000951",
    "#001297",
    "#182694",
    "#333F99",
    "#515992",
]

colors_neon = [
    "#00FFFF",    # циан
    "#b05cff",    # фиолетовый
    "#ffea00",    # ярко-желтый
    "#ff2b2b",    # красный
    "#02b3ff",    # голубой
    "#43ff43",    # зеленый
    "#ff8c00",    # оранжевый
    "#ff69b4",    # розовый
    "#00ff7f",    # весенне-зеленый
]

colors_aqua = [
    "#003D69",    # синий
    "#ff5b0f",    # оранжевый
    "#007600",    # зеленый
    "#8902ea",    # фиолетовый
    "#eff300",    # желтый
    "#ff0000",    # красный
    "#17becf",    # бирюзовый
    "#8c564b",    # коричневый
    "#e377c2",    # розовый
    "#698477",    # желто-зеленый
]

colors_red = [
    "#a70000",    # красный
    "#0071C1",    # синий
    "#0FCE0F",    # зеленый
    "#eff300",    # желтый
    "#8902ea",    # фиолетовый
    "#ff7b00",    # оранжевый
    "#59eeff",    # бирюзовый
    "#8c564b",    # коричневый
    "#e377c2",    # розовый
    "#698477",    # желто-зеленый
]

colors_gray = [
    "#000000",
    "#C4C4C4",
    "#808080",
]

# --- Базовая тема (общие для всех параметры) ---

_base_theme = {
    'figure.figsize': FIG_SIZE,
    'lines.linewidth': 1,
    'lines.markersize': 7,
    'figure.autolayout': True,
    'hist.bins': 20,
    'axes.grid': True,
    'grid.linestyle': '-',
    'grid.linewidth': 2.0,
    'grid.alpha': 0.3,
    'xtick.direction': 'in',
    'ytick.direction': 'in',
    'xtick.major.size': 3.0,
    'ytick.major.size': 3.0,
    'axes.titleweight': 'normal',
    'legend.frameon': True,
    'legend.fontsize': 'large',
    'legend.loc': 'upper right',
    'font.family': 'sans-serif',
    'font.sans-serif': ['Roboto', 'Arial', 'DejaVu Sans'],
    'axes.titlesize': 'large',
    'axes.labelsize': 'large',
    'xtick.labelsize': 'large',
    'ytick.labelsize': 'large',
}

# --- white_theme ---

COLOR_WHITE_THEME_DARK = "#474747"
COLOR_WHITE_THEME_FACE = "#C6D4DF"

white_theme = {
    **_base_theme,
    'figure.facecolor': COLOR_WHITE_THEME_FACE,
    'axes.facecolor': COLOR_WHITE,
    'axes.edgecolor': "#114044",
    'savefig.facecolor': COLOR_WHITE,
    'savefig.edgecolor': COLOR_WHITE,
    'axes.labelcolor': COLOR_WHITE_THEME_DARK,
    'grid.color': COLOR_WHITE_THEME_DARK,
    'xtick.color': COLOR_WHITE_THEME_DARK,
    'ytick.color': COLOR_WHITE_THEME_DARK,
    'text.color': COLOR_WHITE_THEME_DARK,
    'lines.marker': '+',
    'legend.framealpha': 0.55,
    'legend.facecolor': '#F0F0F0',
    'legend.edgecolor': '#BDBDBD',
    'axes.prop_cycle': cycler('color', colors_aqua),
}

# --- aqua_theme ---

COLOR_AQUA_THEME_MEIN = "#D1E5F1"
COLOR_AQUA_THEME_LABEL = "#3D4E71"
COLOR_AQUA_THEME_TEXT = "#152838"

aqua_theme = {
    **_base_theme,
    'figure.facecolor': COLOR_WHITE,
    'axes.facecolor': COLOR_AQUA_THEME_MEIN,
    'axes.edgecolor': COLOR_WHITE,
    'savefig.facecolor': COLOR_WHITE,
    'savefig.edgecolor': "#828282",
    'axes.labelcolor': COLOR_AQUA_THEME_LABEL,
    'axes.titlesize': 'medium',
    'axes.labelsize': 'medium',
    'xtick.color': COLOR_AQUA_THEME_LABEL,
    'ytick.color': COLOR_AQUA_THEME_LABEL,
    'xtick.major.size': 0.0,
    'ytick.major.size': 0.0,
    'grid.color': COLOR_WHITE,
    'grid.alpha': 1.0,
    'text.color': COLOR_AQUA_THEME_TEXT,
    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_WHITE,
    'axes.prop_cycle': cycler('color', colors_aqua),
}

# --- mars_theme ---

COLOR_MARS_THEME_MEIN = "#F5DCDC"
COLOR_MARS_THEME_LABEL = "#713D3D"
COLOR_MARS_THEME_TEXT = "#152838"

mars_theme = {
    **_base_theme,
    'figure.facecolor': COLOR_WHITE,
    'axes.facecolor': COLOR_MARS_THEME_MEIN,
    'axes.edgecolor': COLOR_WHITE,
    'savefig.facecolor': COLOR_WHITE,
    'savefig.edgecolor': "#828282",
    'axes.labelcolor': COLOR_MARS_THEME_LABEL,
    'xtick.color': COLOR_MARS_THEME_LABEL,
    'ytick.color': COLOR_MARS_THEME_LABEL,
    'grid.color': COLOR_WHITE,
    'grid.alpha': 1.0,
    'text.color': COLOR_MARS_THEME_TEXT,
    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_WHITE,
    'axes.prop_cycle': cycler('color', colors_red),
}

# --- dark_space_theme ---

COLOR_SPACE_THEME_WHITE = "#DED5FE"
COLOR_SPACE_THEME_VIOLET = "#CECEFE"
COLOR_SPACE_THEME_DARK_VIOLET = "#8282B9"
COLOR_SPACE_THEME_DARK = '#1E1E2F'

dark_space_theme = {
    **_base_theme,
    'figure.facecolor': COLOR_SPACE_THEME_DARK,
    'axes.facecolor': COLOR_SPACE_THEME_DARK,
    'axes.edgecolor': COLOR_SPACE_THEME_DARK,
    'savefig.facecolor': '#1E1E2F',
    'savefig.edgecolor': '#1E1E2F',
    'axes.labelcolor': COLOR_SPACE_THEME_DARK_VIOLET,
    'xtick.color': COLOR_SPACE_THEME_DARK_VIOLET,
    'ytick.color': COLOR_SPACE_THEME_DARK_VIOLET,
    'grid.color': COLOR_SPACE_THEME_DARK_VIOLET,
    'grid.linewidth': 1.0,
    'grid.alpha': 1.0,
    'text.color': COLOR_SPACE_THEME_VIOLET,
    'lines.marker': '.',
    'legend.framealpha': 0.07,
    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_WHITE,
    'font.family': 'monospace',
    'font.serif': ['Times New Roman', 'Georgia', 'Palatino', 'DejaVu Serif'],
    'font.sans-serif': ['DejaVu Sans', 'Arial', 'Helvetica', 'Verdana'],
    'font.monospace': ['DejaVu Sans Mono', 'Ubuntu Mono', 'Fira Mono', 'JetBrains Mono', 'PT Mono'],
    'axes.prop_cycle': cycler('color', colors_neon),
}

# --- contrast_theme ---

contrast_theme = {
    **_base_theme,
    'figure.facecolor': COLOR_WHITE,
    'axes.facecolor': COLOR_WHITE,
    'axes.edgecolor': COLOR_BLACK,
    'savefig.facecolor': COLOR_WHITE,
    'savefig.edgecolor': COLOR_WHITE,
    'axes.labelcolor': COLOR_BLACK,
    'xtick.color': COLOR_BLACK,
    'ytick.color': COLOR_BLACK,
    'grid.color': COLOR_GRAY,
    'grid.alpha': 1.0,
    'text.color': COLOR_BLACK,
    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_GRAY,
    'axes.prop_cycle': cycler('color', colors_gray),
}

# --- vacuum_theme ---

vacuum_theme = {
    **_base_theme,
    'figure.facecolor': COLOR_WHITE,
    'axes.facecolor': COLOR_WHITE,
    'axes.edgecolor': COLOR_WHITE,
    'savefig.facecolor': COLOR_WHITE,
    'savefig.edgecolor': COLOR_WHITE,
    'axes.grid': False,
    'axes.labelcolor': COLOR_WHITE,
    'xtick.color': COLOR_WHITE,
    'ytick.color': COLOR_WHITE,
    'xtick.major.size': 0,
    'ytick.major.size': 0,
    'grid.color': COLOR_WHITE,
    'text.color': COLOR_BLACK,
    'font.family': 'monospace',
    'font.monospace': ['DejaVu Sans Mono', 'Ubuntu Mono', 'Fira Mono', 'JetBrains Mono', 'PT Mono'],
    'legend.frameon': False,
    'axes.prop_cycle': cycler('color', colors_blue),
}

# --- Словарь доступных тем ---

ALL_THEMES = {
    "white": white_theme,
    "aqua": aqua_theme,
    "mars": mars_theme,
    "dark_space": dark_space_theme,
    "contrast": contrast_theme,
    "vacuum": vacuum_theme,
}


def set_plt_params(**kwargs):
    plt.rcParams.update(**kwargs)


def set_style(theme: str) -> None:
    if theme not in ALL_THEMES:
        raise ValueError(
            f"Тема '{theme}' не найдена. "
            f"Доступные темы: {', '.join(ALL_THEMES)}"
        )
    plt.rcParams.update(ALL_THEMES[theme])
