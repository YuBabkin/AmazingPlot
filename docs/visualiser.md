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

Отрисовка данных на одном графике.

```python
def plot(self, x_col: str, y_cols: Union[str, List[str]], labels=None, **kwargs):
    """
    Args:
        x_col (str): название колонки для оси X
        y_cols (str | List[str]): название(я) колонки(ок) для оси Y
        labels: подписи для графиков
        **kwargs: дополнительные параметры стиля
    """
```

### multiplot()

Отрисовка нескольких наборов данных по нескольким осям.

```python
def multiplot(self, x_cols, y_cols, labels=None, split_ax=None, **kwargs):
    """
    Args:
        x_cols: список колонок для оси X
        y_cols: список колонок для оси Y
        labels: подписи графиков
        split_ax: по какой оси группировать данные ('X' или 'Y')
    """
```

### multiplot_by_group()

Построение сетки подграфиков с группировкой по значению колонки.

```python
def multiplot_by_group(self, x_col, y_col, gr_col, **kwargs):
    """
    Args:
        x_col (str | List[str]): колонка(и) для оси X
        y_col (str | List[str]): колонка(и) для оси Y
        gr_col (str): колонка для группировки данных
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
