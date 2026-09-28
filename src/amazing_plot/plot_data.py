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
            'marker': '+',
            'markersize': 8,
            'linestyle': 'None',
            'alpha': 0.7,
        }
        self.hist_params = {
            'bins': None,
            'range': None,
            'density': False,
            'histtype': 'bar',
            'cumulative': False,
            'log': False,
            'stacked': False,
            'alpha': 0.6,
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

    def set_hist(self, **kwargs):
        """
        Обновить настройки гистограмм, сохранив их для следующих вызовов.

        Args:
            **kwargs: параметры plt.hist (bins, range, density, histtype,
                cumulative, log, stacked, alpha и др.).
        """
        self.hist_params.update(**kwargs)

    def plot(self, x_cols, y_cols, labels=None, shared_ax=None, **kwargs):
        """
        Построить один или несколько подграфиков по колонкам DataFrame.

        При одном x и нескольких y с shared_ax='Y' все кривые рисуются
        на одной оси. Иначе каждая пара x/y раскладывается по сетке
        подграфиков: по строкам при shared_ax='X', по столбцам при 'Y'.

        Args:
            x_cols (str | List[str]): колонка(и) для оси X.
            y_cols (str | List[str]): колонка(и) для оси Y.
            labels: подписи кривых; по умолчанию имена колонок.
            shared_ax ('X' | 'Y' | None): по какой оси группировать
                подграфики; None — автоматически ('Y' при нескольких x).
            **kwargs: дополнительные параметры стиля.
        """
        style = self.style | kwargs
        if not isinstance(x_cols, list):
            x_cols = [x_cols]
        if not isinstance(y_cols, list):
            y_cols = [y_cols]

        if shared_ax == 'X':
            self.shared_ax = 'X'
        elif shared_ax == 'Y':
            self.shared_ax = 'Y'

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

    def hist(self, cols, shared_ax=None, labels=None, **kwargs):
        """
        Построить гистограммы распределения значений колонок.

        По умолчанию на каждую колонку создаётся отдельный подграфик.
        При shared_ax='X' все колонки рисуются на одной оси (удобно
        сравнивать распределения). Настройки берутся из self.hist_params
        и переопределяются kwargs.

        Args:
            cols (str | List[str]): колонка(и) для построения гистограмм.
            shared_ax ('X' | 'Y' | None): 'X' — наложить все колонки на одну
                ось; 'Y' или None — подграфик на каждую колонку.
            labels: подписи; по умолчанию имена колонок.
            **kwargs: параметры plt.hist (bins, density, histtype и др.).
        """
        hist_kwargs = self.hist_params | kwargs
        if not isinstance(cols, list):
            cols = [cols]
        if labels is None:
            labels = cols

        if shared_ax == 'X':
            self.shared_ax = 'X'
        if shared_ax == 'Y':
            self.shared_ax = 'Y'

        y_name = 'density' if hist_kwargs.get('density') else 'count'
        self.names_col_x = ['Значение']

        if self.shared_ax == 'X':
            self.names_col_y = [y_name]
            for label, col in zip(labels, cols):
                plt.subplot(1, 1, 1)
                plt.hist(self.data[col], label=label, **hist_kwargs)
        else:
            self.names_col_y = [y_name] * len(cols)
            for i, (label, col) in enumerate(zip(labels, cols)):
                plt.subplot(*SIZE_SUBPLOT[len(cols)], i + 1)
                plt.hist(self.data[col], label=label, **hist_kwargs)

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


    def plot_group_box_plot(self,path='IMG/'):
        # функция для отрисовки усатых коробочек
        # необходимо добавить её вызов в plotting.py
        print(self.data.columns)
        # for ['dR'б'dEpsilon', 'dTheta', 'dR1']
        plt.clf()
        data_boxes_dR, data_boxes_dE, data_boxes_dT, data_boxes_dr1 = [],[],[],[]
        labels = []
        for n_norad in self.data['numberNORAD'].unique():
            v_norad = self.data[self.data["numberNORAD"] == n_norad]
            data_boxes_dR.append(v_norad['dR'])
            data_boxes_dE.append(v_norad['dEpsilon'])
            data_boxes_dT.append(v_norad['dTheta'])
            data_boxes_dr1.append(v_norad['dR1'])
            labels.append(str(n_norad))

        fig, axs = plt.subplots(2, 2, figsize=(14, 10)) #сетка

        axs[0, 0].boxplot(data_boxes_dR, labels=labels)
        axs[0, 0].set_title("Распределение dR")
        axs[0, 0].set_xlabel("Номер NORAD")
        axs[0, 0].set_xticklabels(labels, rotation=45, ha='right')

        axs[0, 1].boxplot(data_boxes_dE, labels=labels)
        axs[0, 1].set_title("Распределение dEpsilon")
        axs[0, 1].set_xlabel("Номер NORAD")
        axs[0, 1].set_xticklabels(labels, rotation=45, ha='right')

        axs[1, 0].boxplot(data_boxes_dT, labels=labels)
        axs[1, 0].set_title("Распределение dTheta")
        axs[1, 0].set_xlabel("Номер NORAD")
        axs[1, 0].set_xticklabels(labels, rotation=45, ha='right')

        axs[1, 1].boxplot(data_boxes_dr1, labels=labels)
        axs[1, 1].set_title("Распределение dR1")
        axs[1, 1].set_xlabel("Номер NORAD")
        axs[1, 1].set_xticklabels(labels, rotation=45, ha='right')
        fig.tight_layout()



        # plt.boxplot(data_boxes, labels=labels)
        # plt.title("Распределение ошибок (Boxplot)")
        # plt.xlabel("Номер NORAD")

        # plt.ylabel("Значение ошибки")
        # # plt.show()

        # plt.savefig(f'{path}aaaaaaaaaaaalol.png')
        fig.savefig(f'{path}/aaaaaaaaaaaalol.png')
        print(f'тест-3{path}')

        plt.close(fig)