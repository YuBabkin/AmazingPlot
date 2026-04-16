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
import pandas as pd
from amazing_plot import VisualiserBigData, set_style

# Загрузка данных
data = pd.read_csv('data/data.csv', sep=';')

# Установка стиля
set_style('aqua')

# Создание визуализатора
v_ot = VisualiserBigData(data)

# Построение графиков
x_cols = ['r', 'epsilon', 'theta', 'r1']
y_cols = ['dR', 'dEpsilon', 'dTheta', 'dR1']
v_ot.multiplot(x_cols, y_cols)
```
