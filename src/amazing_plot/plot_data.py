"""
Класс VisualiserBigData для удобной отрисовки данных из DataFrame.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from typing import Union, List

from .standalone_plots import (
    SIZE_SUBPLOT,
    DEFAULT_MARKER_SIZE,
    DEFAULT_MARKER,
    DEFAULT_LINESTYLE,
    DEFAULT_ALPHA,
)


class VisualiserBigData:
    """Умная отрисовка данных из DataFrame."""

    def __init__(self, data: pd.DataFrame):
        self.data = data
        self.style = {
            'marker': DEFAULT_MARKER,
            'markersize': DEFAULT_MARKER_SIZE,
            'linestyle': DEFAULT_LINESTYLE,
            'alpha': DEFAULT_ALPHA,
        }
        self.shared_ax = 'Y'

    def set_style(self, **kwargs):
        aliases = {'ms': 'markersize', 'mec': 'markeredgecolor',
                   'mfc': 'markerfacecolor', 'mew': 'markeredgewidth',
                   'ls': 'linestyle', 'lw': 'linewidth'}
        for alias, canonical in aliases.items():
            if alias in kwargs:
                kwargs[canonical] = kwargs.pop(alias)
        self.style.update(**kwargs)

    def plot(self, x_col: str, y_cols: Union[str, List[str]],
              labels=None, **kwargs):
        style = self.style | kwargs

        if not isinstance(y_cols, list):
            y_cols = [y_cols]
        if labels is None:
            labels = [None] * len(y_cols)

        self.names_col_x = x_col
        self.names_col_y = y_cols

        for label, _y in zip(labels, y_cols):
            plt.plot(self.data[x_col], self.data[_y], label=label, **style)

    def multiplot(self, x_cols, y_cols, labels=None, split_ax=None, **kwargs):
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





    def multiplot_by_group(self,
                           x_col: Union[str, List[str]],
                           y_col: Union[str, List[str]],
                           gr_col: str, **kwargs) -> None:
        style = self.style | kwargs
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

        if self.shared_ax == 'X':
            for gr in groups:
                df = self.data[self.data[gr_col] == gr]
                for _x in x_col:
                    for j, _y in enumerate(y_col):
                        plt.subplot(*SIZE_SUBPLOT[len(y_col)], j + 1)
                        plt.plot(df[_x], df[_y], label=gr, **style)
        else:
            for gr in groups:
                df = self.data[self.data[gr_col] == gr]
                for i, _x in enumerate(x_col):
                    for _y in y_col:
                        plt.subplot(*SIZE_SUBPLOT[len(x_col)], i + 1)
                        plt.plot(df[_x], df[_y], label=gr, **style)

        self._synchronize_axes_scales()

    def _get_discrete_colors(self, n):
        cmap = plt.colormaps['hsv']
        return cmap(np.linspace(0, 1, n))

    def scatter_colored(self, x_cols: str, y_col: str,
                        colored_col: str, **kwargs):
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
                        c=self.data[colored_col], cmap='viridis', **style)

        plt.colorbar(label='Значение показателя')

    def plot_discrete_colored(self,
                              x_cols: Union[str, List[str]],
                              y_col: Union[str, List[str]],
                              colored_param: str, **kwargs):
        colors = kwargs.pop('colors', None)
        style = self.style | kwargs
        unique_values = self.data[colored_param].unique()
        if colors is None:
            colors = self._get_discrete_colors(len(unique_values))

        if not isinstance(x_cols, list):
            x_cols = [x_cols]
        if not isinstance(y_col, list):
            y_col = [y_col]

        self.shared_ax = 'Y' if len(x_cols) > 1 else 'X'
        self.names_col_x = x_cols
        self.names_col_y = y_col

        if self.shared_ax == 'Y':
            for i, _x in enumerate(x_cols):
                plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i + 1)
                for num, val in enumerate(unique_values):
                    data_subset = self.data[self.data[colored_param] == val]
                    if data_subset.empty:
                        continue
                    plt.plot(data_subset[_x], data_subset[y_col[0]],
                             color=colors[num % len(colors)],
                             label=f'{val}',
                             **style)
        else:
            for j, _y in enumerate(y_col):
                plt.subplot(*SIZE_SUBPLOT[len(y_col)], j + 1)
                for num, val in enumerate(unique_values):
                    data_subset = self.data[self.data[colored_param] == val]
                    if data_subset.empty:
                        continue
                    plt.plot(data_subset[x_cols[0]], data_subset[_y],
                             color=colors[num % len(colors)],
                             label=f'{val}',
                             **style)

        self._synchronize_axes_scales()

    def plot_continuous_colored(self,
                                x_cols: Union[str, List[str]],
                                y_col: str,
                                color_col: str,
                                bins: int = 10, **kwargs):
        style = self.style | kwargs

        cmap = plt.colormaps['cool']
        colors = cmap(np.linspace(0, 1, bins))

        d_min, d_max = self.data[color_col].min(), self.data[color_col].max()
        limits = np.linspace(d_min, d_max, bins + 1)

        if not isinstance(x_cols, list):
            x_cols = [x_cols]

        self.shared_ax = 'Y'
        self.names_col_x = x_cols
        self.names_col_y = [y_col]

        for i, _x in enumerate(x_cols):
            plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i + 1)

            for num in range(bins):
                lo = limits[num]
                hi = limits[num + 1]
                filt = (self.data[color_col] >= lo) & (
                    self.data[color_col] < hi)
                data_subset = self.data[filt]
                if data_subset.empty:
                    continue
                plt.plot(data_subset[_x], data_subset[y_col],
                         color=colors[num],
                         label=f'{color_col}: {lo:.3f} - {hi:.3f}',
                         **style)

        self._synchronize_axes_scales()

    def decorate(self, x_labels: list = None, y_labels: list = None,
                 legend: bool = False,
                 title: Union[str, List[str]] = '',
                 grid: bool = True,
                 show: bool = True,
                 file_name: str = None,
                 close: bool = False, **kwargs):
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
            plt.suptitle(title, fontsize=20)

        self._synchronize_axes_scales()

        if file_name:
            plt.savefig(file_name, **kwargs)
        if show:
            plt.show()
        if close:
            plt.close()

    def _synchronize_axes_scales(self):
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