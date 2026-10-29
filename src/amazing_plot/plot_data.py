"""
Класс VisualiserBigData для удобной отрисовки данных из DataFrame.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from mpl_toolkits.axes_grid1 import make_axes_locatable
from typing import Union, List

SIZE_SUBPLOT = {
    1: (1, 1),
    2: (2, 1),
    3: (3, 1),
    4: (2, 2),
}

#TODO стоит добавить при сохранении графиков bbox_inches='tight'
#TODO принт о том, что файл графика сохранён?
#TODO  выставить  , dpi=100 при сохранении


def _normalize_axes(ax):
    """Вернуть переданные оси в виде списка."""
    if ax is None:
        return None
    if hasattr(ax, 'plot'):
        return [ax]
    return list(np.asarray(ax, dtype=object).flat)


def _axis_for(axes, index):
    """Выбрать ось для подграфика или сообщить о нехватке осей."""
    if len(axes) == 1:
        return axes[0]
    if index >= len(axes):
        raise ValueError(
            f'Передано {len(axes)} осей, требуется как минимум {index + 1}'
        )
    return axes[index]


def _normalize_labels(labels, default, expected):
    """Привести подписи к списку нужной длины."""
    if labels is None:
        labels = default
    elif isinstance(labels, str):
        labels = [labels]
    else:
        labels = list(labels)

    if len(labels) != expected:
        raise ValueError(
            f'Передано подписей: {len(labels)}, требуется: {expected}'
        )
    return labels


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
            'bins': 50,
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


    def set_hist_style(self, **kwargs):
        """
        Обновить настройки гистограмм, сохранив их для следующих вызовов.

        Args:
            **kwargs: параметры plt.hist (bins, range, density, histtype,
                cumulative, log, stacked, alpha и др.).
        """
        self.hist_params.update(**kwargs)


    def plot(self, x_cols, y_cols, labels=None, shared_ax=None, ax=None, **kwargs):
        """
        Построить один или несколько подграфиков по колонкам DataFrame.

        При одном x и нескольких y с shared_ax='Y' все кривые рисуются
        на одной оси. Иначе каждая пара x/y раскладывается по сетке
        подграфиков: по строкам при shared_ax='X', по столбцам при 'Y'.

        Args:
            x_cols (str | List[str]): колонка(и) для оси X.
            y_cols (str | List[str]): колонка(и) для оси Y.
            labels: подписи кривых; по умолчанию имена колонок. При
                shared_ax='X' задаются для x_cols, иначе — для y_cols.
            shared_ax ('X' | 'Y' | None): по какой оси группировать
                подграфики; None — не менять режим предыдущего вызова
                (по умолчанию 'Y').
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все кривые рисуются на ней.
            **kwargs: дополнительные параметры стиля.
        """
        style = self.style | kwargs
        axes = _normalize_axes(ax)
        if not isinstance(x_cols, list):
            x_cols = [x_cols]
        if not isinstance(y_cols, list):
            y_cols = [y_cols]

        # по какой оси группировать данные?
        if shared_ax == 'X':
            self.shared_ax = 'X'
        elif shared_ax == 'Y':
            self.shared_ax = 'Y'

        # запомнить название колонок, что бы потом подписать оси графиков
        self.names_col_x = x_cols
        self.names_col_y = y_cols

        # несколько подписей на одну ось
        if self.shared_ax == 'X':
            labels = _normalize_labels(labels, x_cols, len(x_cols))
        else:
            labels = _normalize_labels(labels, y_cols, len(y_cols))

        if self.shared_ax == 'X':
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    if axes is None:
                        target = plt.subplot(*SIZE_SUBPLOT[len(y_cols)], j + 1)
                    else:
                        target = _axis_for(axes, j)
                    target.plot(self.data[_x], self.data[_y], label=labels[i],
                                **style)
        else:
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    if axes is None:
                        target = plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i + 1)
                    else:
                        target = _axis_for(axes, i)
                    target.plot(self.data[_x], self.data[_y], label=labels[j],
                                **style)

        self._synchronize_axes_scales(axes)

    def plot_by_group(self,
                      x_col: Union[str, List[str]],
                      y_col: Union[str, List[str]],
                      gr_col: str, ax=None, **kwargs) -> None:
        """
        Построить подграфики с разбиением данных по значениям колонки.

        Для каждого уникального значения gr_col рисуется отдельная кривая
        (одна линия на группу); цвет берётся из палитры hsv или из colors.
        Строки с пропусками в gr_col не входят в группы и рисуются
        отдельными серыми точками.

        Args:
            x_col (str | List[str]): колонка(и) для оси X.
            y_col (str | List[str]): колонка(и) для оси Y.
            gr_col (str): колонка для группировки данных.
            colors (list, optional): цвета групп; по умолчанию палитра hsv.
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все группы рисуются на ней.
            **kwargs: дополнительные параметры стиля.

        Raises:
            KeyError: если хотя бы одна из колонок отсутствует в данных.
        """
        colors = kwargs.pop('colors', None)
        style = self.style | kwargs
        axes = _normalize_axes(ax)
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

        groups = self.data[gr_col].dropna().unique()
        if colors is None:
            cmap = plt.colormaps['hsv']
            colors = cmap(np.linspace(0, 1, len(groups)))

        missing = self.data[self.data[gr_col].isna()]
        missing_style = {
            'marker': 'o',
            's': (style.get('markersize') or 8) ** 2,
            'alpha': style.get('alpha', 0.7),
            'color': 'gray',
            'zorder': 3,
        }

        if self.shared_ax == 'X':
            for _x in x_col:
                for j, _y in enumerate(y_col):
                    if axes is None:
                        target = plt.subplot(*SIZE_SUBPLOT[len(y_col)], j + 1)
                    else:
                        target = _axis_for(axes, j)
                    for num, gr in enumerate(groups):
                        df = self.data[self.data[gr_col] == gr]
                        target.plot(df[_x], df[_y], label=gr,
                                    color=colors[num % len(colors)], **style)
                    if not missing.empty:
                        target.scatter(missing[_x], missing[_y],
                                       **missing_style)
        else:
            for i, _x in enumerate(x_col):
                for _y in y_col:
                    if axes is None:
                        target = plt.subplot(*SIZE_SUBPLOT[len(x_col)], i + 1)
                    else:
                        target = _axis_for(axes, i)
                    for num, gr in enumerate(groups):
                        df = self.data[self.data[gr_col] == gr]
                        target.plot(df[_x], df[_y], label=gr,
                                    color=colors[num % len(colors)], **style)
                    if not missing.empty:
                        target.scatter(missing[_x], missing[_y],
                                       **missing_style)

        self._synchronize_axes_scales(axes)

    def hist(self, cols, shared_ax=None, labels=None, ax=None, **kwargs):
        """
        Построить гистограммы распределения значений колонок.

        При shared_ax='X' все колонки рисуются на одной оси (удобно
        сравнивать распределения). При shared_ax='Y' для каждой колонки
        создаётся отдельный подграфик. Настройки берутся из self.hist_params
        и переопределяются kwargs.

        Args:
            cols (str | List[str]): колонка(и) для построения гистограмм.
            shared_ax ('X' | 'Y' | None): 'X' — наложить все колонки на одну
                ось; 'Y' — подграфик на каждую колонку; None — не менять
                режим предыдущего вызова (по умолчанию 'Y').
            labels: подписи; по умолчанию имена колонок.
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все гистограммы рисуются на ней.
            **kwargs: параметры plt.hist (bins, density, histtype и др.).
        """
        hist_kwargs = self.hist_params | kwargs
        axes = _normalize_axes(ax)
        if not isinstance(cols, list):
            cols = [cols]
        labels = _normalize_labels(labels, cols, len(cols))

        if shared_ax == 'X':
            self.shared_ax = 'X'
        if shared_ax == 'Y':
            self.shared_ax = 'Y'

        y_name = 'density' if hist_kwargs.get('density') else 'count'
        self.names_col_x = ['Значение']

        if self.shared_ax == 'X':
            self.names_col_y = [y_name]
            for label, col in zip(labels, cols):
                target = plt.subplot(1, 1, 1) if axes is None else _axis_for(axes, 0)
                target.hist(self.data[col], label=label, **hist_kwargs)
        else:
            self.names_col_y = [y_name] * len(cols)
            for i, (label, col) in enumerate(zip(labels, cols)):
                if axes is None:
                    target = plt.subplot(*SIZE_SUBPLOT[len(cols)], i + 1)
                else:
                    target = _axis_for(axes, i)
                target.hist(self.data[col], label=label, **hist_kwargs)

        self._synchronize_axes_scales(axes)

    def plothist(self, x_col: str, y_col: str, hist_kwargs=None, ax=None, **kwargs):
        """
        Совмещённый график зависимости и гистограммы.

        Слева строится график y_col(x_col), справа — горизонтальная
        гистограмма распределения y_col. Оси располагаются рядом и не
        перекрываются. Настройки гистограммы берутся из self.hist_params
        и переопределяются hist_kwargs.

        Если текущая фигура уже занята другими подграфиками, для
        совмещённого графика создаётся новая фигура, чтобы гистограмма
        не накладывалась на них. Повторные вызовы без ax на той же фигуре
        рисуются на общих осях (серия накладывается на один график).

        Args:
            x_col (str): колонка для оси X.
            y_col (str): колонка для оси Y и для гистограммы.
            hist_kwargs (dict, optional): параметры plt.hist.
            ax (Axes | sequence[Axes], optional): одна ось — рядом с ней
                создаётся ось для гистограммы; две оси — используются как
                график и гистограмма соответственно.
            **kwargs: дополнительные параметры стиля графика.
        """
        style = self.style | kwargs
        hist_params = self.hist_params | (hist_kwargs or {})
        hist_params['orientation'] = 'horizontal'

        self.shared_ax = 'Y'
        y_name = 'density' if hist_params.get('density') else 'count'
        self.names_col_x = [x_col, y_name]
        self.names_col_y = [y_col]

        axes = _normalize_axes(ax)
        if axes is not None:
            if len(axes) == 1:
                ax = axes[0]
                fig = ax.figure
                if ax not in fig.axes:
                    raise ValueError(
                        'Переданная ось не принадлежит фигуре'
                    )

                # Для одной оси создаём соседнюю ось гистограммы.
                # Важно делить Y, а не X: у горизонтальной гистограммы
                # по X откладывается количество.
                ax_hist = self._get_plothist_hist_axes(ax)
                if ax_hist is None:
                    divider = make_axes_locatable(ax)
                    ax_hist = divider.append_axes(
                        'right', size='35%', pad=0.1, sharey=ax
                    )
                    ax._plothist_hist_ax = ax_hist
            elif len(axes) == 2:
                ax, ax_hist = axes
                if ax.figure is not ax_hist.figure:
                    raise ValueError(
                        'Оси графика и гистограммы должны быть '
                        'в одной фигуре'
                    )
                if not ax_hist.get_shared_y_axes().joined(ax, ax_hist):
                    ax_hist.sharey(ax)
            else:
                raise ValueError(
                    'plothist принимает одну ось или две оси '
                    '(график и гистограмма)'
                )
        else:
            fig = plt.gcf()
            cached = getattr(fig, '_plothist_axes', None)
            if cached is not None and all(
                    axis in fig.axes for axis in cached):
                ax, ax_hist = cached
            else:
                # Если фигура уже занята посторонними осями, начинаем
                # новую: иначе гистограмма перекроет существующие
                # подграфики.
                ax = ax_hist = None
                if fig.axes:
                    fig = plt.figure()

            # Два графика в одном окне: слева зависимость (2/3), справа
            # гистограмма (1/3). Оси переиспользуются: повторные вызовы
            # рисуются на том же окне.
            if ax is None:
                gs = fig.add_gridspec(1, 2, width_ratios=[2, 1])
                ax = fig.add_subplot(gs[0, 0])
                ax_hist = fig.add_subplot(gs[0, 1], sharey=ax)
                fig._plothist_axes = (ax, ax_hist)

        plt.sca(ax)

        ax.plot(self.data[x_col], self.data[y_col], **style)
        ax_hist.hist(self.data[y_col], **hist_params)
        ax_hist.tick_params(labelleft=False)

        self._synchronize_axes_scales([ax])

    @staticmethod
    def _get_plothist_hist_axes(ax):
        """Вернуть ранее созданную ось гистограммы для переданной оси."""
        ax_hist = getattr(ax, '_plothist_hist_ax', None)
        if (ax_hist is not None
                and ax_hist.figure is ax.figure
                and ax_hist in ax.figure.axes):
            return ax_hist
        return None

    def scatter_colored(self, x_cols: str, y_col: str,
                        colored_col: str, ax=None, **kwargs):
        """
        Построить точечные графики с раскраской точек по числовой колонке.

        Для каждой колонки из x_cols создаётся отдельный подграфик;
        цвет точек задаётся непрерывной шкалой cmap='prism' по значениям
        colored_col, справа добавляется colorbar.

        Args:
            x_cols (str | List[str]): колонка(и) для оси X.
            y_col (str): колонка для оси Y.
            colored_col (str): колонка, по значениям которой красятся точки.
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все точки рисуются на ней.
            **kwargs: дополнительные параметры стиля.
        """
        cmap = plt.colormaps['prism']
        style = self.style | kwargs
        axes = _normalize_axes(ax)
        style.pop('markersize', None)

        if not isinstance(x_cols, list):
            x_cols = [x_cols]

        self.shared_ax = 'Y'
        self.names_col_x = x_cols
        self.names_col_y = [y_col]

        mappable = None
        for i, _x in enumerate(x_cols):
            if axes is None:
                target = plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i + 1)
            else:
                target = _axis_for(axes, i)
            mappable = target.scatter(
                self.data[_x], self.data[y_col],
                c=self.data[colored_col], cmap=cmap, **style
            )

        if axes is None:
            plt.colorbar(mappable, label='Значение показателя')
        else:
            plt.colorbar(mappable, label='Значение показателя', ax=axes)

        self._synchronize_axes_scales(axes)

    def decorate(self, x_labels: list = None, y_labels: list = None,
                 legend: bool = False,
                 title: Union[str, List[str]] = '',
                 grid: bool = True,
                 show: bool = True,
                 file_name: str = None,
                 close: bool = True, ax=None, **kwargs):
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
            ax (Axes | sequence[Axes], optional): оформляемые оси.
                По умолчанию — все оси текущей фигуры, кроме colorbar.
            **kwargs: дополнительные аргументы plt.savefig().
        """
        axes = _normalize_axes(ax)
        if axes is None:
            axes = [axis for axis in plt.gcf().get_axes()
                    if not hasattr(axis, '_colorbar')]
        if not axes:
            return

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

        x_labels = self._match_labels(x_labels, len(axes))
        y_labels = self._match_labels(y_labels, len(axes))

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
            fig = axes[0].figure
            for old_legend in list(fig.legends):
                if getattr(old_legend, '_amazing_plot_legend', False):
                    old_legend.remove()
            if handles:
                fig_legend = fig.legend(handles, labels)
                fig_legend._amazing_plot_legend = True

        if isinstance(title, list):
            if title:
                for i, ax in enumerate(axes):
                    ax.set_title(title[i] if i < len(title) else title[-1])
        else:
            axes[0].figure.suptitle(title)

        self._synchronize_axes_scales(axes)

        if file_name:
            axes[0].figure.savefig(file_name, bbox_inches='tight', **kwargs)
        if show:
            plt.show()
        if close:
            plt.close(axes[0].figure)

    @staticmethod
    def _match_labels(labels, n_axes):
        """ Дополнить список подписей до числа осей последним значением.

        Если осей больше, чем подписей, недостающие берутся из последней
        подписи; пустой список заменяется пустыми строками.
        """
        if not labels:
            return [''] * n_axes
        if len(labels) < n_axes:
            labels = labels + [labels[-1]] * (n_axes - len(labels))
        return labels

    def _synchronize_axes_scales(self, axes=None):
        """
        Синхронизировать масштабы осей всех подграфиков текущей фигуры.

        При shared_ax='X' общей становится ось X, иначе — ось Y.
        Colorbar из обработки исключаются.
        """
        if axes is None:
            axes = [ax for ax in plt.gcf().get_axes()
                    if not hasattr(ax, '_colorbar')]
        if not axes:
            return
        ref = axes[0]
        if self.shared_ax == 'X':
            shared = ref.get_shared_x_axes()
            for ax in axes:
                if not shared.joined(ax, ref):
                    ax.sharex(ref)
        else:
            shared = ref.get_shared_y_axes()
            for ax in axes:
                if not shared.joined(ax, ref):
                    ax.sharey(ref)
