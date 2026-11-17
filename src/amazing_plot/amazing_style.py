"""
Модуль для установки стилей отрисовки графиков

Автор: Юрий Бабкин

Дата: 2026-02-11 18:10
"""

import matplotlib.pyplot as plt
from itertools import product
from cycler import cycler, Cycler


FIG_SIZE = (14, 9)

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
    "#ff3c00",    # красный
    "#00ff00",    # зеленый
    "#b05cff",    # фиолетовый
    "#ffea00",    # ярко-желтый
    "#02b3ff",    # голубой
    "#ff8c00",    # оранжевый
    "#ff69b4",    # розовый
    "#74ffd7",    # весенне-зеленый
]

colors_aqua = [
    "#003D69",    # синий
    "#ff4800",    # оранжевый
    "#007600",    # зеленый
    "#8902ea",    # фиолетовый
    "#eff300",    # желтый
    "#b60000",    # красный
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
    'font.size': 13,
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
    'grid.linewidth': 0.5,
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
    'xtick.major.size': 0.0,
    'ytick.major.size': 0.0,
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
    'xtick.major.size': 0.0,
    'ytick.major.size': 0.0,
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
    'xtick.major.size': 0.0,
    'ytick.major.size': 0.0,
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

# --- Словарь готовых палитр цветов ---

ALL_PALETTES = {
    "blue": colors_blue,
    "neon": colors_neon,
    "aqua": colors_aqua,
    "red": colors_red,
    "gray": colors_gray,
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


def _as_step_values(value):
    """Значение стиля как список шагов.

    Строка и скаляр считаются одним шагом, последовательность
    (список, кортеж, массив) — несколькими.
    """
    if isinstance(value, str):
        return [value]
    try:
        return list(value)
    except TypeError:
        return [value]


def set_style(theme: str) -> None:
    """ Устанавливает тему оформления графиков.

    Применяет ко всем последующим графикам набор параметров matplotlib
    (цвета, фон, сетка, подписи осей и т.д.) из словаря выбранной темы.
    Цикл цветов линий задаётся отдельно функцией set_cycle().

    :param theme: название темы.
                  Доступные темы: white, aqua, mars, dark_space, contrast, vacuum.
    :raises TypeError: если theme не является строкой
    :raises ValueError: если тема с таким названием не найдена
    :return: None

    Пример использования::

        from amazing_plot import set_style, set_cycle

        set_style('aqua')                     # выбрать тему оформления
        set_cycle('neon')                     # готовая палитра цветов
        set_cycle(['black', 'gray', 'red'])   # произвольные цвета
    """
    if not isinstance(theme, str):
        raise TypeError(
            f'Название темы должно быть строкой, получено {type(theme).__name__}. '
            'Для установки цикла цветов используйте set_cycle()'
        )
    if theme not in ALL_THEMES:
        raise ValueError(
            f"Тема '{theme}' не найдена. "
            f"Доступные темы: {', '.join(ALL_THEMES)}"
        )
    plt.rcParams.update(ALL_THEMES[theme])


def set_cycle(cycle: str | list[str] | list[dict] | Cycler) -> None:
    """ Устанавливает цикл цветов или стилей графиков.

    :param cycle: одно из:
        - название готовой палитры из ALL_PALETTES: 'blue', 'neon', 'aqua',
          'red', 'gray';
        - список цветов, например ['red', 'blue'] или colors_blue;
        - список словарей стилей, например
          [{'color': 'red', 'marker': 'o', 'linestyle': '-'},
           {'color': 'blue', 'marker': 's', 'linestyle': '--'}]
          (значение-список внутри словаря разворачивается в несколько шагов);
        - готовый объект cycler.Cycler.
    :raises ValueError: если палитра не найдена или передан пустой список
    :raises TypeError: если передан неподдерживаемый тип
    :return: None

    Пример использования::

        from amazing_plot import set_cycle
        from amazing_plot.amazing_style import colors_red

        set_cycle('neon')                    # готовая палитра из файла
        set_cycle(colors_red)                # готовая константа цветов
        set_cycle(['black', 'gray', 'red'])  # произвольные цвета
    """
    if isinstance(cycle, str):
        if cycle not in ALL_PALETTES:
            raise ValueError(
                f"Палитра '{cycle}' не найдена. "
                f"Доступные палитры: {', '.join(ALL_PALETTES)}"
            )
        cycle = cycler('color', ALL_PALETTES[cycle])
    elif isinstance(cycle, list):
        if not cycle:
            raise ValueError('Список цветов не может быть пустым')
        if isinstance(cycle[0], dict):
            if any(not isinstance(props, dict) for props in cycle):
                raise TypeError(
                    'Все элементы списка стилей должны быть словарями'
                )
            if any(not props for props in cycle):
                raise ValueError('Словари стилей не могут быть пустыми')

            keys = set(cycle[0])
            if any(set(props) != keys for props in cycle):
                raise ValueError(
                    'Все словари стилей должны содержать одинаковый набор ключей'
                )

            steps = []
            for props in cycle:
                norm = {k: _as_step_values(v) for k, v in props.items()}
                for combo in product(*norm.values()):
                    steps.append(dict(zip(norm.keys(), combo)))

            if not steps:
                raise ValueError(
                    'Списки значений в словарях стилей не могут быть пустыми'
                )

            result = None
            for key in steps[0]:
                step = cycler(key, [s[key] for s in steps])
                result = step if result is None else Cycler(result, step, zip)
            cycle = result
        else:
            cycle = cycler('color', cycle)
    elif not isinstance(cycle, Cycler):
        raise TypeError(
            'Цикл должен быть названием палитры, списком цветов, '
            'списком словарей стилей или объектом Cycler'
        )
    plt.rcParams['axes.prop_cycle'] = cycle

