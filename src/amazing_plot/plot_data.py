"""
Класс VisualiserBigData для удобной отрисовки данных из DataFrame.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from typing import Union, List

SIZE_SUBPLOT = {
    1: (1, 1),
    2: (2, 1),
    3: (3, 1),
    4: (2, 2),
}

DEFAULT_MARKER_SIZE = 8
DEFAULT_MARKER = '+'
DEFAULT_LINESTYLE = 'None'
DEFAULT_ALPHA = 0.7


class VisualiserBigData:
    """Умная отрисовка данных из DataFrame."""

    def __init__(self, data: pd.DataFrame):
        """
        Инициализация визуализатора.

        Args:
            data (pd.DataFrame): данные для визуализации.
        """
        self.data = data
        self.style = {
            'marker': DEFAULT_MARKER,
            'markersize': DEFAULT_MARKER_SIZE,
            'linestyle': DEFAULT_LINESTYLE,
            'alpha': DEFAULT_ALPHA,
        }
        self.shared_ax = 'Y'
        self.names_col_x = []
        self.names_col_y = []

    def set_style(self, **kwargs):
        """
        Обновить стиль отрисовки, сохранив его для следующих вызовов.

        Поддерживаются короткие псевдонимы matplotlib: ms, mec, mfc, mew,
        ls, lw.

        Args:
            **kwargs: параметры стиля matplotlib (marker, markersize,
                linestyle, alpha и др.).
        """
        aliases = {'ms': 'markersize', 'mec': 'markeredgecolor',
                   'mfc': 'markerfacecolor', 'mew': 'markeredgewidth',
                   'ls': 'linestyle', 'lw': 'linewidth'}
        for alias, canonical in aliases.items():
            if alias in kwargs:
                kwargs[canonical] = kwargs.pop(alias)
        self.style.update(**kwargs)

    def plot(self, x_cols, y_cols, labels=None, split_ax=None, **kwargs):
        """
        Построить один или несколько подграфиков по колонкам DataFrame.

        При одном x и нескольких y с split_ax='Y' все кривые рисуются
        на одной оси. Иначе каждая пара x/y раскладывается по сетке
        подграфиков: по строкам при shared_ax='X', по столбцам при 'Y'.

        Args:
            x_cols (str | List[str]): колонка(и) для оси X.
            y_cols (str | List[str]): колонка(и) для оси Y.
            labels: подписи кривых; по умолчанию имена колонок.
            split_ax ('X' | 'Y' | None): по какой оси группировать
                подграфики; None — автоматически ('Y' при нескольких x).
            **kwargs: дополнительные параметры стиля.
        """
        style = self.style | kwargs
        if not isinstance(x_cols, list):
            x_cols = [x_cols]
        if not isinstance(y_cols, list):
            y_cols = [y_cols]

        if split_ax == 'X':
            self.shared_ax = 'X'
        elif split_ax == 'Y':
            self.shared_ax = 'Y'
        else:
            self.shared_ax = 'Y' if len(x_cols) > 1 else 'X'

        self.names_col_x = x_cols
        self.names_col_y = y_cols

        if self.shared_ax == 'X':
            if labels is None:
                labels = x_cols
        else:
            if labels is None:
                labels = y_cols

        if self.shared_ax == 'X':
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    plt.subplot(*SIZE_SUBPLOT[len(y_cols)], j + 1)
                    plt.plot(self.data[_x], self.data[_y], label=labels[i],
                             **style)
        else:
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i + 1)
                    plt.plot(self.data[_x], self.data[_y], label=labels[j],
                             **style)

        self._synchronize_axes_scales()

    def plot_by_group(self,
                           x_col: Union[str, List[str]],
                           y_col: Union[str, List[str]],
                           gr_col: str, **kwargs) -> None:
        """
        Построить подграфики с разбиением данных по значениям колонки.

        Для каждого уникального значения gr_col рисуется отдельная кривая
        (одна линия на группу); цвет берётся из палитры hsv или из colors.

        Args:
            x_col (str | List[str]): колонка(и) для оси X.
            y_col (str | List[str]): колонка(и) для оси Y.
            gr_col (str): колонка для группировки данных.
            colors (list, optional): цвета групп; по умолчанию палитра hsv.
            **kwargs: дополнительные параметры стиля.

        Raises:
            KeyError: если хотя бы одна из колонок отсутствует в данных.
        """
        colors = kwargs.pop('colors', None)
        style = self.style | kwargs
        style.pop('color', None)
        if not isinstance(x_col, list):
            x_col = [x_col]
        if not isinstance(y_col, list):
            y_col = [y_col]

        required_cols = {gr_col} | set(x_col) | set(y_col)
        missing = required_cols - set(self.data.columns)
        if missing:
            raise KeyError(
                f"Следующие колонки отсутствуют в данных: {missing}"
            )

        self.shared_ax = 'Y' if len(x_col) > 1 else 'X'
        self.names_col_x = x_col
        self.names_col_y = y_col

        groups = self.data[gr_col].unique()
        if colors is None:
            cmap = plt.colormaps['hsv']
            colors = cmap(np.linspace(0, 1, len(groups)))

        if self.shared_ax == 'X':
            for num, gr in enumerate(groups):
                df = self.data[self.data[gr_col] == gr]
                for _x in x_col:
                    for j, _y in enumerate(y_col):
                        plt.subplot(*SIZE_SUBPLOT[len(y_col)], j + 1)
                        plt.plot(df[_x], df[_y], label=gr,
                                 color=colors[num % len(colors)], **style)
        else:
            for num, gr in enumerate(groups):
                df = self.data[self.data[gr_col] == gr]
                for i, _x in enumerate(x_col):
                    for _y in y_col:
                        plt.subplot(*SIZE_SUBPLOT[len(x_col)], i + 1)
                        plt.plot(df[_x], df[_y], label=gr,
                                 color=colors[num % len(colors)], **style)

        self._synchronize_axes_scales()

    def scatter_colored(self, x_cols: str, y_col: str,
                        colored_col: str, **kwargs):
        """
        Построить точечные графики с раскраской точек по числовой колонке.

        Для каждой колонки из x_cols создаётся отдельный подграфик;
        цвет точек задаётся непрерывной шкалой cmap='prism' по значениям
        colored_col, справа добавляется colorbar.

        Args:
            x_cols (str | List[str]): колонка(и) для оси X.
            y_col (str): колонка для оси Y.
            colored_col (str): колонка, по значениям которой красятся точки.
            **kwargs: дополнительные параметры стиля.
        """
        cmap = plt.colormaps['prism']
        style = self.style | kwargs
        style.pop('markersize', None)

        if not isinstance(x_cols, list):
            x_cols = [x_cols]

        self.shared_ax = 'Y'
        self.names_col_x = x_cols
        self.names_col_y = [y_col]

        for i, _x in enumerate(x_cols):
            plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i + 1)
            plt.scatter(self.data[_x], self.data[y_col],
                        c=self.data[colored_col], cmap=cmap, **style)

        plt.colorbar(label='Значение показателя')

        self._synchronize_axes_scales()

    def decorate(self, x_labels: list = None, y_labels: list = None,
                 legend: bool = False,
                 title: Union[str, List[str]] = '',
                 grid: bool = True,
                 show: bool = True,
                 file_name: str = None,
                 close: bool = False, **kwargs):
        """
        Оформить построенные графики: подписи, легенда, заголовок, сетка.

        Args:
            x_labels: подписи оси X (по умолчанию — колонки последнего plot).
            y_labels: подписи оси Y (по умолчанию — колонки последнего plot).
            legend (bool): показать общую легенду без дублей.
            title (str | List[str]): заголовок; список — заголовок
                на каждый подграфик.
            grid (bool): показывать сетку.
            show (bool): вызвать plt.show().
            file_name (str, optional): путь для сохранения рисунка.
            close (bool): закрыть рисунок после отображения.
            **kwargs: дополнительные аргументы plt.savefig().
        """
        axes = [ax for ax in plt.gcf().get_axes()
                if not hasattr(ax, '_colorbar')]

        if x_labels is None:
            x_labels = self.names_col_x
        if y_labels is None:
            y_labels = self.names_col_y

        if not isinstance(x_labels, list):
            x_labels = [x_labels]
        if not isinstance(y_labels, list):
            y_labels = [y_labels]

        if self.shared_ax == 'X':
            x_labels = [', '.join(x_labels)] * len(axes)
        if self.shared_ax == 'Y':
            y_labels = [', '.join(y_labels)] * len(axes)

        for i, ax in enumerate(axes):
            ax.set_xlabel(x_labels[i])
            ax.set_ylabel(y_labels[i])
            ax.grid(grid)

        if legend:
            handles = []
            labels = []
            seen = set()
            for ax in axes:
                for h, l in zip(*ax.get_legend_handles_labels()):
                    if l not in seen:
                        handles.append(h)
                        labels.append(l)
                        seen.add(l)
            if handles:
                plt.gcf().legend(handles, labels)

        if isinstance(title, list):
            for i, ax in enumerate(axes):
                ax.set_title(title[i] if i < len(title) else title[-1])
        else:
            # plt.suptitle(title, fontsize=14)
            plt.suptitle(title)

        self._synchronize_axes_scales()

        if file_name:
            plt.savefig(file_name, **kwargs)
        if show:
            plt.show()
        if close:
            plt.close()

    def _synchronize_axes_scales(self):
        """
        Синхронизировать масштабы осей всех подграфиков текущей фигуры.

        При shared_ax='X' общей становится ось X, иначе — ось Y.
        Colorbar из обработки исключаются.
        """
        axes = [ax for ax in plt.gcf().get_axes()
                if not hasattr(ax, '_colorbar')]
        if not axes:
            return
        if self.shared_ax == 'X':
            for ax in axes:
                ax.sharex(axes[0])
        else:
            for ax in axes:
                ax.sharey(axes[0])
