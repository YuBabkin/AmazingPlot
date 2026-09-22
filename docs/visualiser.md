# Класс VisualiserBigData

Основной класс для визуализации данных из DataFrame.

## Инициализация

```python
class VisualiserBigData:
    def __init__(self, data: pd.DataFrame):
        """
        Инициализация с исходными данными
        Args:
            data (pd.DataFrame): данные для визуализации
        """
```

## Методы

### plot()

Отрисовка нескольких наборов данных по нескольким осям.

Если указать один `x_col` и `split_ax='Y'`, все кривые из `y_cols`
будут построены на одной оси. Явное задание `split_ax='Y'` обязательно:
при `split_ax=None` и одном `x_col` кривые разносятся по отдельным
подграфикам.

```python
def plot(self, x_cols, y_cols, labels=None, split_ax=None, **kwargs):
    """
    Args:
        x_cols (str | List[str]): колонка(и) для оси X
        y_cols (str | List[str]): колонка(и) для оси Y
        labels: подписи графиков
        split_ax: по какой оси группировать данные ('X' или 'Y')
        **kwargs: дополнительные параметры стиля
    """
```

```python
v.plot('x_col', ['y1', 'y2'], split_ax='Y')  # кривые на одной оси
```

### plot_by_group()

Построение сетки подграфиков с группировкой по значению колонки.

```python
def plot_by_group(self, x_col, y_col, gr_col, **kwargs):
    """
    Args:
        x_col (str | List[str]): колонка(и) для оси X
        y_col (str | List[str]): колонка(и) для оси Y
        gr_col (str): колонка для группировки данных
        colors: цвета групп (по умолчанию hsv-палитра)
        **kwargs: параметры стиля
    """
```

### decorate()

Оформление графика: подписи, заголовки, легенда, сохранение в файл.

```python
def decorate(self, x_labels=None, y_labels=None, legend=False, title='', 
                 grid=True, show=True, file_name=None, close=False, **kwargs):
    """
    Args:
        x_labels: подписи оси X
        y_labels: подписи оси Y
        legend: показать легенду
        title: заголовок графика
        grid: показать сетку
        show: показать график
        file_name: имя файла для сохранения
        close: закрыть график после отображения
    """
```
