"""Тесты standalone-функций amazing_plot.standalone_plots."""

import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from amazing_plot.plot_data import VisualiserBigData
from amazing_plot.standalone_plots import (
    decorate_plot,
    multiplot_by_group,
    plot_with_group,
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
