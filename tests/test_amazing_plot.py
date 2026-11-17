"""Тесты эффекта свечения amazing_plot.amazing_plot."""

import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt
import pytest

from amazing_plot import pplot, pscatter


@pytest.fixture(autouse=True)
def _clean_state():
    """Закрыть фигуры до и после каждого теста."""
    plt.close('all')
    yield
    plt.close('all')


def test_pscatter_with_none_size():
    """pscatter должен принимать s=None как обычный scatter."""
    pscatter([1, 2], [2, 3], s=None)

    assert len(plt.gca().collections) == 3


def test_pplot_with_multiple_lines():
    """pplot поддерживает несколько линий и рисует свечение для каждой."""
    result = pplot([1, 2], [1, 2], [2, 1])

    assert isinstance(result, list)
    assert len(result) == 2
    # две исходные линии и по два слоя свечения на каждую
    assert len(plt.gca().lines) == 6
