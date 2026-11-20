"""Тесты standalone-функций amazing_plot.standalone_plots."""

import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest
from matplotlib.axes import Axes

from amazing_plot.plot_data import VisualiserBigData
from amazing_plot.standalone_plots import (
    decorate_plot,
    multiplot_by_group,
    plot_df,
    plot_dual,
    plot_with_group,
    plot_with_start_label,
    set_limits,
)


@pytest.fixture(autouse=True)
def _clean_state():
    """Закрыть фигуры до и после каждого теста."""
    plt.close('all')
    yield
    plt.close('all')


@pytest.fixture()
def data():
    rng = np.random.default_rng(0)
    return pd.DataFrame({
        'x': rng.normal(size=50),
        'y': rng.normal(size=50),
        'c': rng.normal(size=50),
        'g': np.tile(['g1', 'g2'], 25),
    })


def test_plot_with_group_sets_labels(data):
    """Группы должны попадать в легенду."""
    plot_with_group(data, 'x', 'y', 'g')

    labels = {line.get_label() for line in plt.gca().get_lines()}
    assert labels == {'g1', 'g2'}


def test_multiplot_by_group_more_than_four_columns(data):
    """Для 5+ колонок раскладка строится динамически."""
    df = data.copy()
    for i in range(4):
        df[f'x{i}'] = data['x']

    cols = [f'x{i}' for i in range(4)] + ['x']

    multiplot_by_group(df, cols, 'y', 'g')

    assert len(plt.gcf().axes) == len(cols)


def test_decorate_plot_closes_given_figure():
    """close=True закрывает фигуру переданных осей, а не текущую."""
    fig1, ax1 = plt.subplots()
    fig2, _ = plt.subplots()

    decorate_plot(ax=ax1, show=False, close=True)

    numbers = plt.get_fignums()
    assert fig1.number not in numbers
    assert fig2.number in numbers


def test_set_limits_ignores_colorbar(data):
    """set_limits не должен менять пределы colorbar."""
    VisualiserBigData(data).scatter_colored('x', 'y', 'c')
    plot_ax, colorbar_ax = plt.gcf().get_axes()
    colorbar_limits = colorbar_ax.get_ylim()

    set_limits(LIM_Y=(-5, 5))

    assert plot_ax.get_ylim() == (-5, 5)
    assert colorbar_ax.get_ylim() == colorbar_limits


def test_plot_df_returns_axes(data):
    """plot_df возвращает ось графика."""
    result = plot_df(data, 'x', 'y')

    assert isinstance(result, Axes)
    assert result is plt.gca()


def test_plot_dual_returns_two_axes(data):
    """plot_dual возвращает [левая ось, правая ось]."""
    result = plot_dual(data, 'x', 'y', 'c', show=False)

    assert isinstance(result, np.ndarray)
    assert len(result) == 2
    assert result[0].get_ylabel() == 'y'
    assert result[1].get_ylabel() == 'c'


def test_plot_with_start_label_returns_axes():
    """plot_with_start_label возвращает ось графика."""
    df = pd.DataFrame({
        'time': pd.date_range('2025-01-01', periods=3, freq='h'),
        'x': [1, 2, 3],
        'y': [3, 2, 1],
    })

    result = plot_with_start_label(df, 'x', 'y')

    assert isinstance(result, Axes)


def test_plot_with_group_returns_axes(data):
    """plot_with_group возвращает ось графика."""
    result = plot_with_group(data, 'x', 'y', 'g')

    assert isinstance(result, Axes)


def test_multiplot_by_group_returns_axes(data):
    """multiplot_by_group возвращает Axes или ndarray осей."""
    one = multiplot_by_group(data, 'x', 'y', 'g')
    assert isinstance(one, Axes)

    plt.close('all')
    many = multiplot_by_group(data, ['x', 'c'], 'y', 'g')
    assert isinstance(many, np.ndarray)
    assert len(many) == 2


def test_decorate_plot_returns_axes():
    """decorate_plot возвращает оформленные оси."""
    _, ax = plt.subplots()

    result = decorate_plot(ax=ax, show=False)

    assert result is ax


def test_set_limits_returns_axes(data):
    """set_limits возвращает оси, к которым применены пределы."""
    _, ax = plt.subplots()

    result = set_limits(LIM_Y=(-5, 5), ax=ax)

    assert result is ax
