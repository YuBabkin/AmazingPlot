# Документация amazing-plot

Библиотека для продвинутой визуализации данных с поддержкой различных стилей и эффектов.

## Установка

```bash
poetry add /путь/до/amazing_plot --path
```

или

```bash
pip3 install -e /абсолютный/путь/до/amazing_plot
```

## Быстрый старт

```python
from amazing_plot import VisualiserBigData, set_style

# Загрузка данных
v_ot = VisualiserBigData.read_csv('data/example_data.csv')

# Установка стиля
set_style('aqua')

# Построение графиков
x_cols = ['r', 'epsilon', 'theta', 'r1']
y_cols = ['dR', 'dEpsilon', 'dTheta', 'dR1']
v_ot.plot(x_cols, y_cols)
```
