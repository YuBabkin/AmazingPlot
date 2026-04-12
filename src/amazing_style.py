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


def set_white_style():
    COLOR_WHITE = "#FFFFFF"
    COLOR_DARK = "#474747"
    COLOR_FACE = "#C6D4DF"

    plt.rcParams.update({
        'figure.figsize': FIG_SIZE,

        # Фон и области
        'figure.facecolor': COLOR_FACE,      # цвет полей графика
        'axes.facecolor': COLOR_WHITE,
        'axes.edgecolor': "#114044",
        'savefig.facecolor': COLOR_WHITE,
        'savefig.edgecolor': COLOR_WHITE,

        # Цвета осей и текста
        'axes.labelcolor': COLOR_DARK,
        'axes.titleweight': 'bold',
        'axes.titlesize': 'medium',
        'axes.labelsize': 'medium',

        'xtick.color': COLOR_DARK,
        'ytick.color': COLOR_DARK,
        'xtick.direction': 'in',
        'ytick.direction': 'in',
        'xtick.major.size': 3.0,
        'ytick.major.size': 3.0,

        # Сетка
        'axes.grid': True,
        'grid.color': COLOR_DARK,
        'grid.linestyle': '-',
        'grid.linewidth': 0.7,
        'grid.alpha': 0.3,

        # Линии графиков
        'lines.linewidth': 1,
        'lines.markersize': 7,
        # 'lines.marker': '+',

        # Цвета текста
        'text.color': COLOR_TEXT,                   #???? заголовок, тики, анотации, легенда... НАДО ЛИ?!!
        # --- параметры шрифтов
        'font.family': 'sans-serif',
        'font.sans-serif': ['Arial', 'DejaVu Sans',      # приоритетный список шрифтов
                            'Liberation Sans',
                            'Bitstream Vera Sans',
                            'sans-serif'],
        'legend.fontsize': 10,
        'axes.titlesize': 20,
        'axes.labelsize': 16,
        'xtick.labelsize': 14,
        'ytick.labelsize': 14,

        # Легенда
        'legend.frameon': True,
        'legend.framealpha': 0.75,
        'legend.facecolor': '#F0F0F0',
        'legend.edgecolor': '#BDBDBD',
        'legend.fontsize': 'x-large', #'medium',
        'legend.loc': 'best',

        # Размеры шрифтов для снапшотов (context)
        'figure.autolayout': True,

        # Диаграммы и графики
        'hist.bins': 20

    })
    # Цвета графиков по умолчанию
    # new_colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    set_cycles_color('aqua')


def set_aqua_style():
    set_white_style()

    COLOR_WHITE = "#FFFFFF"
    COLOR_MEIN = "#D1E5F1"
    COLOR_LABEL = "#3D4E71"
    COLOR_TEXT = "#152838"
    plt.rcParams.update({
        # Фон и области
        'figure.facecolor': COLOR_WHITE,
        'axes.facecolor': COLOR_MEIN,
        'axes.edgecolor': COLOR_WHITE,
        'savefig.facecolor': "#FFFFFF",
        'savefig.edgecolor': "#828282",    #????????

        # Цвета осей и текста
        'axes.labelcolor': COLOR_LABEL,
        'axes.titleweight': 'normal',
        'axes.titlesize': 'medium',
        'axes.labelsize': 'medium',

        # отметки на осях
        'xtick.color': COLOR_LABEL,
        'ytick.color': COLOR_LABEL,
        'xtick.direction': 'in',
        'ytick.direction': 'in',
        'xtick.major.size': 0.0,
        'ytick.major.size': 0.0,

        # Сетка
        'grid.color': COLOR_WHITE,

        'text.color': COLOR_TEXT,                   #???? заголовок, тики, анотации, легенда... НАДО ЛИ?!!
        # --- параметры шрифтов
        'font.family': 'sans-serif',                     # основное семейство – без засечек
        'font.sans-serif': ['Arial', 'DejaVu Sans',      # приоритетный список шрифтов
                            'Liberation Sans',
                            'Bitstream Vera Sans',
                            'sans-serif'],
        'legend.fontsize': 10,
        'axes.titlesize': 20,
        'axes.labelsize': 16,
        'xtick.labelsize': 14,
        'ytick.labelsize': 14,

        # Легенда
        'legend.frameon': True,
        'legend.framealpha': 0.85,
        'legend.facecolor': COLOR_WHITE,
        'legend.edgecolor': COLOR_WHITE,
        'legend.fontsize': 'x-large', #'medium',
        'legend.loc': 'best',

        # Размеры шрифтов для снапшотов (context)
        'figure.autolayout': True,

        # Диаграммы и графики
        'hist.bins': 10
    })
    set_cycles_color('aqua')


def set_red_style():
    # близнец аквастайла, изменён только основной цвет
    COLOR_WHITE = "#FFFFFF"
    COLOR_MEIN = "#F5DCDC"
    COLOR_LABEL = "#713D3D"
    COLOR_TEXT = "#152838"
    plt.rcParams.update({
        'figure.figsize': FIG_SIZE,

        # Фон и области
        'figure.facecolor': COLOR_WHITE,
        'axes.facecolor': COLOR_MEIN,
        'axes.edgecolor': COLOR_WHITE,
        'savefig.facecolor': "#FFFFFF",
        'savefig.edgecolor': "#828282",

        # Цвета осей и текста
        'axes.labelcolor': COLOR_LABEL,
        'axes.titleweight': 'normal',
        'axes.titlesize': 'medium',
        'axes.labelsize': 'medium',

        'xtick.color': COLOR_LABEL,
        'ytick.color': COLOR_LABEL,
        'xtick.direction': 'in',
        'ytick.direction': 'in',
        'xtick.major.size': 0.0,
        'ytick.major.size': 0.0,

        # Сетка
        'axes.grid': True,
        'grid.color': COLOR_WHITE,
        'grid.linestyle': '-',
        'grid.linewidth': 0.8,
        'grid.alpha': 0.7,

        # Линии графиков
        'lines.linewidth': 1,
        'lines.markersize': 7,

        'text.color': COLOR_TEXT,
        # --- параметры шрифтов
        'font.family': 'sans-serif',                     # основное семейство – без засечек
        'font.sans-serif': ['Arial', 'DejaVu Sans',      # приоритетный список шрифтов
                            'Liberation Sans',
                            'Bitstream Vera Sans',
                            'sans-serif'],
        'legend.fontsize': 10,
        'axes.titlesize': 20,
        'axes.labelsize': 16,
        'xtick.labelsize': 14,
        'ytick.labelsize': 14,

        # Легенда
        'legend.frameon': True,
        'legend.framealpha': 0.85,
        'legend.facecolor': COLOR_WHITE,
        'legend.edgecolor': COLOR_WHITE,
        'legend.fontsize': 'x-large', #'medium',
        'legend.loc': 'best',

        # Размеры шрифтов для снапшотов (context)
        'figure.autolayout': True,

        # Диаграммы и графики
        'hist.bins': 10
    })
    set_cycles_color('red')


def set_dark_style():
    COLOR_WHITE = "#DED5FE"
    COLOR_VIOLET = "#CECEFE"
    COLOR_DARK_VIOLET = "#8282B9"
    COLOR_DARK = '#1E1E2F'
    plt.rcParams.update({
        'figure.figsize': FIG_SIZE,

        # Фон и области
        'figure.facecolor': COLOR_DARK,
        'axes.facecolor': COLOR_DARK,
        'axes.edgecolor': COLOR_DARK,
        'savefig.facecolor': '#1E1E2F',
        'savefig.edgecolor': '#1E1E2F',

        # Цвета осей и текста
        'axes.labelcolor': COLOR_VIOLET,

        # 'axes.titleweight': 'bold',
        'axes.titlesize': 'large',
        'axes.labelsize': 'medium',

        'xtick.color': COLOR_DARK,
        'ytick.color': COLOR_DARK,
        'xtick.direction': 'in',
        'ytick.direction': 'in',
        'xtick.major.size': 0.0,
        'ytick.major.size': 0.0,

        # Сетка добавлена
        'axes.grid': True,
        'grid.color': COLOR_DARK_VIOLET,
        'grid.linestyle': '-',
        'grid.linewidth': 0.8,
        'grid.alpha': 0.2,
        'xtick.color': COLOR_DARK_VIOLET,
        'ytick.color': COLOR_DARK_VIOLET,

        # Линии графиков
        'lines.linewidth': 1,
        'lines.markersize': 5,
        # 'lines.marker': '+',

        # Цвета текста
        'text.color': COLOR_WHITE,
        'font.family': 'monospace',
        # 'font.family': 'serif',
        'font.serif': ['Times New Roman', 'Georgia', 'Palatino', 'DejaVu Serif'],
        'font.sans-serif': ['DejaVu Sans', 'Arial', 'Helvetica', 'Verdana'],
        'font.monospace': ['DejaVu Sans Mono', 'Ubuntu Mono', 'Fira Mono', 'JetBrains Mono', 'PT Mono'],

        'axes.titlesize': 20,
        'axes.labelsize': 16,
        'xtick.labelsize': 14,
        'ytick.labelsize': 14,

        # Легенда
        'legend.frameon': False,
        'legend.facecolor': 'none',
        'legend.edgecolor': 'none',
        'legend.fontsize': 'x-large', #'medium',
        'legend.loc': 'best',

        # Размеры шрифтов для снапшотов (context)
        'figure.autolayout': True,

        # Диаграммы и графики
        'hist.bins': 10
    })
    set_cycles_color('neon')

def set_gray_style():
    plt.rcParams.update({
        'figure.figsize': FIG_SIZE,

        'figure.facecolor': '#B0B0B0',
        'axes.facecolor': '#B0B0B0',
        'axes.edgecolor': '#2A2A2A',
        'axes.labelcolor': '#2A2A2A',
        'axes.titlesize': 'medium',
        'axes.titleweight': 'bold',

        'xtick.color': '#2A2A2A',
        'ytick.color': '#2A2A2A',
        'xtick.direction': 'in',
        'ytick.direction': 'in',

        'grid.color': '#CCCCCC',
        'grid.linestyle': '--',
        'grid.linewidth': 0.7,
        'axes.grid': True,

        'lines.linewidth': 1.0,
        'lines.color': '#2E86AB',
        'lines.markersize': 5,
        # 'lines.marker': '+',


        'legend.frameon': True,
        'legend.facecolor': '#DCDCDC',
        'legend.edgecolor': '#2A2A2A',
        'legend.fontsize': 'x-large', #'medium',
        'legend.loc': 'best',

        'text.color': '#2A2A2A',
        # --- параметры шрифтов
        'font.family': 'sans-serif',                     # основное семейство – без засечек
        'font.sans-serif': ['Arial', 'DejaVu Sans',      # приоритетный список шрифтов
                            'Liberation Sans',
                            'Bitstream Vera Sans',
                            'sans-serif'],
        'axes.labelsize': 11,                             # размер подписей осей
        'xtick.labelsize': 10,                             # размер подписей делений по X
        'ytick.labelsize': 10,                             # размер подписей делений по Y
        'legend.fontsize': 10,                             # размер текста в легенде
        'figure.titlesize': 12,                            # размер заголовка фигуры
    })
    # Цвета графиков по умолчанию
    set_cycles_color('neon')

def set_contrast_style():
    COLOR_WHITE = "#FFFFFF"
    COLOR_BLACK = "#000000"
    COLOR_GRAY  = "#808080"
    COLOR_FACE  = "#F0F0F0"   # светло-серый фон полей

    plt.rcParams.update({
        'figure.figsize': FIG_SIZE,

        # Фон и области
        'figure.facecolor': COLOR_FACE,
        'axes.facecolor': COLOR_WHITE,
        'axes.edgecolor': COLOR_BLACK,
        'savefig.facecolor': COLOR_WHITE,
        'savefig.edgecolor': COLOR_WHITE,

        # Цвета осей и текста
        'axes.labelcolor': COLOR_BLACK,
        'axes.titleweight': 'bold',
        'axes.titlesize': 'medium',
        'axes.labelsize': 'medium',

        'xtick.color': COLOR_BLACK,
        'ytick.color': COLOR_BLACK,
        'xtick.direction': 'in',
        'ytick.direction': 'in',
        'xtick.major.size': 3.0,
        'ytick.major.size': 3.0,

        # Сетка
        'axes.grid': True,
        'grid.color': COLOR_GRAY,
        'grid.linestyle': '-',
        'grid.linewidth': 0.7,
        'grid.alpha': 0.4,

        # Линии графиков
        'lines.linewidth': 1.5,
        'lines.markersize': 6,

        # Цвета текста
        'text.color': COLOR_BLACK,
        'font.family': 'sans-serif',
        'font.sans-serif': ['DejaVu Sans', 'Arial', 'Liberation Sans'],

        # Легенда
        'legend.frameon': True,
        'legend.framealpha': 0.9,
        'legend.facecolor': COLOR_WHITE,
        'legend.edgecolor': COLOR_GRAY,
        'legend.fontsize': 'x-large', #'medium',
        'legend.loc': 'best',

        'figure.autolayout': True,
        'hist.bins': 20,
    })
    # Чёрно-белый контрастный цикл линий
    set_cycles_color('gray')


    # new_colors = ['#d62728', '#1f77b4', '#ff7f0e', '#2ca02c', '#9467bd']
def set_cycles_color(theme):
    match theme:
        case 'blue':
            colors = [
                "#000951",
                "#001297",
                "#182694",
                "#333F99",
                "#515992",
                ]
        case 'neon':
            colors = [
                "#00FFFF",    # Циан (неон)
                "#b05cff",    # фиолетовый (твой)
                "#ffea00",    # ярко-желтый (твой)
                "#ff2b2b",    # красный (твой)
                "#02b3ff",    # голубой (твой)
                "#43ff43",    # зеленый (твой)
                "#ff8c00",    # оранжевый
                "#ff69b4",    # розовый
                "#00ff7f",    # весенне-зеленый
                ]
        case 'aqua':
            colors = [
                "#003D69",    # синий
                "#ff5b0f",    # оранжевый
                "#0FCE0F",    # зеленый
                "#eff300",    # красный
                "#8902ea",    # фиолетовый
                "#ff0000",
                "#17becf",
                "#8c564b",    # коричневый
                "#e377c2",    # розовый
                "#698477"     # желто-зеленый
                ]
        case 'red':
            colors = [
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
        case 'gray':
            colors = [
                "#000000",
                "#C4C4C4",
                "#808080",
                ]
    plt.rcParams['axes.prop_cycle'] = cycler(color=colors)
