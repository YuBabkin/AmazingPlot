"""
[translate: Модуль для установки стилей отрисовки графиков]

[translate: Автор:] Юрий Бабкин

[translate: Дата:] 2026-02-11 18:10

[translate: Описание:]
"""

import matplotlib.pyplot as plt

import numpy as np
import matplotlib.pyplot as plt
from cycler import cycler

FIG_SIZE = (20, 14)

colors_blue = [
    "#000951",
    "#001297",
    "#182694",
    "#333F99",
    "#515992"
    ]
colors_red = [
    "#4A0000",
    "#A12A2A",
    "#C25555",
    "#E08080",
    "#FEABAB"
    ]
colors_neon = [
    "#00FFFF",    # Циан (неон)
    "#b05cff",    # фиолетовый (твой)
    "#ffea00",    # ярко-желтый (твой)
    "#ff2b2b",    # красный (твой)
    "#02b3ff",    # голубой (твой)
    "#43ff43",    # зеленый (твой)
    "#ff8c00",    # оранжевый
    "#ff69b4",    # розовый
    "#00ff7f"     # весенне-зеленый
    ]
colors_aqua = [
    "#003D69",    # синий
    "#ff5b0f",    # оранжевый
    "#007600",    # зеленый
    "#8902ea",    # фиолетовый
    "#eff300",    # красный
    "#ff0000",
    "#17becf",
    "#8c564b",    # коричневый
    "#e377c2",    # розовый
    "#698477"     # желто-зеленый
    ]
colors_mars = [
    "#a70000",    # оранжевый
    "#0071C1",    # синий
    "#0FCE0F",    # зеленый
    "#eff300",    # красный
    "#8902ea",    # фиолетовый
    "#ff7b00",    # серый
    "#59eeff",    # бирюзовый
    "#8c564b",    # коричневый
    "#e377c2",    # розовый
    "#698477"     # желто-зеленый
    ]
colors_gray = [
    "#000000",
    "#C4C4C4",
    "#808080"
    ]


def set_plt_params(**kwargs):
    plt.rcParams.update(**kwargs)

def set_style(theme):

    if not theme in ALL_THEMES:
        raise ValueError(f"Тема '{theme}' не найдена. Доступные темы: {', '.join(ALL_THEMES)}")

    plt.rcParams.update(white_theme)
    plt.rcParams.update(ALL_THEMES[theme])

COLOR_BLACK = "#000000"
COLOR_GRAY  = "#808080"

COLOR_WHITE = "#FFFFFF"
COLOR_WHITE_THEME_DARK = "#474747"
COLOR_WHITE_THEME_FACE = "#C6D4DF"
white_theme = {
    'figure.figsize': FIG_SIZE,

    # Фон и области
    'figure.facecolor': COLOR_WHITE_THEME_FACE,      # цвет полей графика
    'axes.facecolor': COLOR_WHITE,
    'axes.edgecolor': "#114044",
    'savefig.facecolor': COLOR_WHITE,
    'savefig.edgecolor': COLOR_WHITE,

    # Цвета осей и текста
    'axes.labelcolor': COLOR_WHITE_THEME_DARK,
    'axes.titleweight': 'normal',
    'axes.titlesize': 'xx-large',
    'axes.labelsize': 'large',

    # Сетка
    'axes.grid': True,
    'grid.color': COLOR_WHITE_THEME_DARK,
    'grid.linestyle': '-',
    'grid.linewidth': 2.0,
    'grid.alpha': 0.3,

    'xtick.color': COLOR_WHITE_THEME_DARK,
    'ytick.color': COLOR_WHITE_THEME_DARK,
    'xtick.direction': 'in',
    'ytick.direction': 'in',
    'xtick.major.size': 3.0,
    'ytick.major.size': 3.0,

    # Линии графиков
    'lines.linewidth': 1,
    'lines.markersize': 7,
    'lines.marker': '+',

    # Цвета текста
    'text.color': COLOR_WHITE_THEME_DARK,
    # --- параметры шрифтов
    # 'font.family': 'sans-serif', #основное семейство – без засечек  monospace
    'font.family': 'monospace', #основное семейство – без засечек  monospace
    'font.sans-serif': ['Arial', 'DejaVu Sans',      # приоритетный список шрифтов
                        'Liberation Sans',
                        'Bitstream Vera Sans',
                        'sans-serif'],
    # 'font.family': 'sans-serif',

    'font.sans-serif': ['Roboto', 'Arial', 'DejaVu Sans'],

    'legend.fontsize': 10,
    'figure.titlesize': 'xx-large',
    'xtick.labelsize': 'large',
    'ytick.labelsize': 'large',

    # Легенда
    'legend.frameon': True,
    'legend.framealpha': 0.55,
    'legend.facecolor': '#F0F0F0',
    'legend.edgecolor': '#BDBDBD',
    'legend.fontsize': 'large', #'medium',
    'legend.loc': 'upper right',

    # Размеры шрифтов для снапшотов (context)
    'figure.autolayout': True,

    # Диаграммы и графики
    'hist.bins': 20,
    'axes.prop_cycle': cycler('color', colors_aqua)
}


COLOR_AQUA_THEME_MEIN = "#D1E5F1"
COLOR_AQUA_THEME_LABEL = "#3D4E71"
COLOR_AQUA_THEME_TEXT = "#152838"
aqua_theme = {
    # Фон и области
    'figure.facecolor': COLOR_WHITE,
    'axes.facecolor': COLOR_AQUA_THEME_MEIN,
    'axes.edgecolor': COLOR_WHITE,
    'savefig.facecolor': "#FFFFFF",
    'savefig.edgecolor': "#828282",    #????????

    # Цвета осей и текста
    'axes.labelcolor': COLOR_AQUA_THEME_LABEL,
    'axes.titleweight': 'normal',
    'axes.titlesize': 'x-large',
    'axes.labelsize': 'x-large',

    # отметки на осях
    'xtick.color': COLOR_AQUA_THEME_LABEL,
    'ytick.color': COLOR_AQUA_THEME_LABEL,
    'xtick.direction': 'in',
    'ytick.direction': 'in',
    'xtick.major.size': 0.0,
    'ytick.major.size': 0.0,

    # Размеры шрифтов
    'xtick.labelsize': 'large',
    'ytick.labelsize': 'large',
    'legend.fontsize': 'large',

    # Сетка
    'grid.color': COLOR_WHITE,

    'text.color': COLOR_AQUA_THEME_TEXT,                   #???? заголовок, тики, анотации, легенда... НАДО ЛИ?!!
    # --- параметры шрифтов

    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_WHITE,

    'axes.prop_cycle': cycler('color', colors_aqua)
}


COLOR_RED_THEME_MEIN = "#F5DCDC"
COLOR_RED_THEME_LABEL = "#713D3D"
COLOR_RED_THEME_TEXT = "#152838"
mars_theme = {
    # близнец аквастайла, изменён только основной цвет
    # Фон и области
    'figure.facecolor': COLOR_WHITE,
    'axes.facecolor': COLOR_RED_THEME_MEIN,
    'axes.edgecolor': COLOR_WHITE,
    'savefig.facecolor': "#FFFFFF",
    'savefig.edgecolor': "#828282",

    # Цвета осей и текста
    'axes.labelcolor': COLOR_RED_THEME_LABEL,

    'xtick.color': COLOR_RED_THEME_LABEL,
    'ytick.color': COLOR_RED_THEME_LABEL,

    # Сетка
    'axes.grid': True,
    'grid.color': COLOR_WHITE,

    'text.color': COLOR_RED_THEME_TEXT,
    # --- параметры шрифтов

    # Легенда
    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_WHITE,

    'axes.prop_cycle': cycler('color', colors_mars)
}


COLOR_SPACE_THEME_WHITE = "#DED5FE"
COLOR_SPACE_THEME_VIOLET = "#CECEFE"
COLOR_SPACE_THEME_DARK_VIOLET = "#8282B9"
COLOR_SPACE_THEME_DARK = '#1E1E2F'
dark_space_theme = {
    # Фон и области
    'figure.facecolor': COLOR_SPACE_THEME_DARK,
    'axes.facecolor': COLOR_SPACE_THEME_DARK,
    'axes.edgecolor': COLOR_SPACE_THEME_DARK,
    'savefig.facecolor': '#1E1E2F',
    'savefig.edgecolor': '#1E1E2F',

    # Цвета осей и текста
    'axes.labelcolor': COLOR_SPACE_THEME_DARK_VIOLET,
    'xtick.color': COLOR_SPACE_THEME_DARK,
    'ytick.color': COLOR_SPACE_THEME_DARK,
    'grid.linewidth': 1.0,

    # Линии графиков
    'lines.linewidth': 1,
    'lines.markersize': 7,
    'lines.marker': '.',

    # Сетка добавлена
    'grid.color': COLOR_SPACE_THEME_DARK_VIOLET,
    'xtick.color': COLOR_SPACE_THEME_DARK_VIOLET,
    'ytick.color': COLOR_SPACE_THEME_DARK_VIOLET,

    'text.color': COLOR_SPACE_THEME_VIOLET,

    'font.family': 'monospace',
    # 'font.family': 'serif',
    'font.serif': ['Times New Roman', 'Georgia', 'Palatino', 'DejaVu Serif'],
    'font.sans-serif': ['DejaVu Sans', 'Arial', 'Helvetica', 'Verdana'],
    'font.monospace': ['DejaVu Sans Mono', 'Ubuntu Mono', 'Fira Mono', 'JetBrains Mono', 'PT Mono'],

    # Легенда
    # 'legend.frameon': False,
    # 'legend.facecolor': 'none',
    # 'legend.edgecolor': 'none',
    # 'legend.fontsize': 'x-large', #'medium',

    # Легенда
    'legend.frameon': True,
    'legend.framealpha': 0.07,
    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_WHITE,
    'legend.fontsize': 'large', #'medium',
    'legend.loc': 'upper right',

    'axes.prop_cycle': cycler('color', colors_neon)
    }


contrast_theme = {
    'figure.facecolor': COLOR_WHITE,
    'axes.facecolor': COLOR_WHITE,
    'axes.edgecolor': COLOR_BLACK,
    'savefig.facecolor': COLOR_WHITE,
    'savefig.edgecolor': COLOR_WHITE,

    'axes.labelcolor': COLOR_BLACK,

    'xtick.color': COLOR_BLACK,
    'ytick.color': COLOR_BLACK,

    'grid.color': COLOR_GRAY,

    'text.color': COLOR_BLACK,
    'legend.facecolor': COLOR_WHITE,
    'legend.edgecolor': COLOR_GRAY,
    'axes.prop_cycle': cycler('color', colors_gray)
}


ALL_THEMES = {
    "white": white_theme,
    "aqua": aqua_theme,
    "mars": mars_theme,
    "dark_space": dark_space_theme,
    "contrast": contrast_theme
}
