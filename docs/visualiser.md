# Класс VisualiserBigData

Основной класс для визуализации данных из DataFrame.

## Инициализация

```python
class VisualiserBigData:
    def __init__(self, data, **read_csv_kwargs):
        """
        Инициализация с исходными данными

        Args:
            data (pd.DataFrame | str | os.PathLike): данные для визуализации
                или путь к CSV-файлу
            **read_csv_kwargs: параметры pd.read_csv (для пути к файлу)
        """
```

Если передан путь к CSV, данные читаются автоматически; разделитель
определяется сам. Параметры `pd.read_csv` (`sep`, `usecols`, `dtype` и др.)
можно передать в конструктор или в `read_csv()`:

```python
v = VisualiserBigData('data/example_data.csv')
v = VisualiserBigData('data.csv', sep=',', usecols=['x', 'y'])

v = VisualiserBigData.read_csv('data/example_data.csv')
v = VisualiserBigData.read_csv('data.csv', sep=';')
```

## Общие параметры

Методы построения графиков принимают необязательный параметр `ax`:

- одна ось (`Axes`) — все данные рисуются на ней;
- последовательность осей — данные раскладываются по переданным осям.

Если `ax` не указан, используется текущая фигура matplotlib.

## Возвращаемое значение

Функции отрисовки возвращают оси по той же схеме, что и `plt.subplots`:

- одна ось — объект `Axes`;
- несколько осей — одномерный `numpy.ndarray` с осями в порядке создания;
- `plothist()` — массив из двух осей: `[ось графика, ось гистограммы]`.

Colorbar в возвращаемый результат не входит. `pplot()` и `pscatter()`
работают как обычные функции matplotlib и возвращают линии и коллекцию
точек, а не оси.

```python
ax = v.plot('x', 'y')                          # Axes
axes = v.plot(['x1', 'x2'], ['y'], shared_ax='Y')  # ndarray из двух осей
ax_plot, ax_hist = v.plothist('x', 'y')        # ndarray из двух осей
```

## Методы

### plot()

Отрисовка нескольких наборов данных по нескольким осям.

При одном `x_col` и нескольких `y_cols` с `shared_ax='Y'` все кривые
рисуются на одной оси. При `shared_ax='X'` для каждой колонки `y`
создаётся отдельный подграфик.

Параметр `shared_ax` запоминается в объекте. Если передать `None`,
останется режим предыдущего вызова; у нового объекта режим по умолчанию —
`'Y'`. Чтобы поведение не зависело от предыдущих вызовов, задавайте
`shared_ax` явно.

```python
def plot(self, x_cols, y_cols, labels=None, shared_ax=None,
         ax=None, **kwargs):
    """
    Args:
        x_cols (str | List[str]): колонка(и) для оси X
        y_cols (str | List[str]): колонка(и) для оси Y
        labels: подписи графиков; по умолчанию имена колонок. При
            shared_ax='X' задаются для x_cols, иначе — для y_cols
        shared_ax ('X' | 'Y' | None): по какой оси группировать данные
        ax (Axes | sequence[Axes], optional): готовые оси
        **kwargs: дополнительные параметры стиля
    """
```

```python
v.plot('x_col', ['y1', 'y2'], shared_ax='Y')  # кривые на одной оси
v.plot(['x1', 'x2'], ['y1', 'y2'], shared_ax='Y')  # подграфик на каждый x
```

### plot_by_group()

Построение сетки подграфиков с группировкой по значению колонки.

```python
def plot_by_group(self, x_col, y_col, gr_col, ax=None, **kwargs):
    """
    Args:
        x_col (str | List[str]): колонка(и) для оси X
        y_col (str | List[str]): колонка(и) для оси Y
        gr_col (str): колонка для группировки данных
        colors: цвета групп (по умолчанию hsv-палитра)
        ax (Axes | sequence[Axes], optional): готовые оси
        **kwargs: параметры стиля
    """
```

Пропуски в колонке группировки (`NaN`/`None`) не входят в группы:
соответствующие строки рисуются отдельными серыми точками.

### hist()

Построение гистограмм распределения значений колонок.

При `shared_ax='X'` все колонки рисуются на одной оси (удобно сравнивать
распределения). При `shared_ax='Y'` для каждой колонки создаётся отдельный
подграфик. Если передать `None`, останется режим предыдущего вызова;
у нового объекта режим по умолчанию — `'Y'`.

```python
def hist(self, cols, shared_ax=None, labels=None, ax=None,
         same_scale=False, show_norm=False, q=1.0, **kwargs):
    """
    Args:
        cols (str | List[str]): колонка(и) для построения гистограмм
        shared_ax ('X' | 'Y' | None): 'X' — наложить все колонки на одну
            ось; 'Y' — подграфик на каждую колонку
        labels: подписи; по умолчанию имена колонок
        ax (Axes | sequence[Axes], optional): готовые оси
        same_scale (bool): одинаковые пределы X/Y на всех гистограммах
        show_norm (bool): рисовать кривую нормального закона
        q (float): доля данных, остающаяся в центре (0 < q <= 1);
            перед построением отбрасываются значения ниже Q((1−q)/2)
            и выше Q((1+q)/2). По умолчанию 1 — без фильтрации
        **kwargs: параметры plt.hist (bins, density, histtype и др.)
    """
```

```python
v.hist(['y1', 'y2'], shared_ax='X')  # сравнение распределений
v.hist(['y1', 'y2'], shared_ax='Y')  # отдельный подграфик на колонку
v.hist(['y1'], q=0.99)               # без крайних 0.5% с каждого края
```

### set_hist_style()

Глобальные настройки гистограмм, сохраняются для следующих вызовов
(по аналогии с `set_style()`).

```python
def set_hist_style(self, **kwargs):
    """
    Args:
        **kwargs: bins, range, density, histtype, cumulative, log,
            stacked, alpha и др.
    """
```

```python
v.set_hist_style(bins=30, density=True)
```

### plothist()

Совмещённый график зависимости и горизонтальной гистограммы.

Без `ax` создаётся пара осей: слева график, справа гистограмма. Если
текущая фигура уже занята другими подграфиками, создаётся новая фигура.
Повторные вызовы без `ax` переиспользуют созданные оси.

Если передана одна ось, рядом с ней создаётся ось гистограммы. Ось
гистограммы разделяет с графиком ось Y, но не X: по X у горизонтальной
гистограммы откладывается количество. Если переданы две оси, они
используются как график и гистограмма и связываются по Y.

```python
def plothist(self, x_col, y_col, bins=None, hist_kwargs=None,
             ax=None, **kwargs):
    """
    Args:
        x_col (str): колонка для оси X
        y_col (str): колонка для оси Y и для гистограммы
        bins (int | sequence, optional): число или границы бинов
        hist_kwargs (dict, optional): параметры plt.hist
        ax (Axes | sequence[Axes], optional): одна ось — рядом создаётся
            ось гистограммы; две оси — график и гистограмма
        **kwargs: параметры стиля графика
    """
```

```python
v.plothist('x', 'y')
```

### scatter_colored()

Точечный график с раскраской точек по значениям числовой колонки.

Для каждой колонки из `x_cols` создаётся отдельный подграфик; цвет точек
задаётся шкалой `cmap='prism'`, справа добавляется colorbar.

```python
def scatter_colored(self, x_cols, y_col, colored_col, ax=None, **kwargs):
    """
    Args:
        x_cols (str | List[str]): колонка(и) для оси X
        y_col (str): колонка для оси Y
        colored_col (str): колонка, по значениям которой красятся точки
        ax (Axes | sequence[Axes], optional): готовые оси
        **kwargs: дополнительные параметры стиля
    """
```

```python
v.scatter_colored('x', 'y', colored_col='quality')
```

### plot_box()

Коробчатые диаграммы (boxplot) с группировкой по значениям колонки.

Значения `col_group` откладываются по оси X, значения колонок из `cols_x`
— по оси Y. Для каждого уникального значения `col_group` рисуется
отдельная коробочка; строки с пропусками в `col_group` не входят в группы.

Если `cols_x` — список, для каждой колонки создаётся отдельный подграфик
в текущей фигуре. Одна колонка возвращает одну ось. Подписи групп
поворачиваются на 45°, чтобы длинные значения не перекрывались.

```python
def plot_box(self, col_group, cols_x, ax=None, **kwargs):
    """
    Args:
        col_group (str): колонка группировки; её значения идут по X
        cols_x (str | List[str]): колонка(и) со значениями для коробочек
            (ось Y)
        ax (Axes | sequence[Axes], optional): готовые оси; для нескольких
            колонок нужно передать не меньше осей, чем колонок
        **kwargs: параметры Axes.boxplot (notch, showfliers,
            patch_artist, widths и др.)
    """
```

```python
v.plot_box('group', 'dR')
v.plot_box('group', ['dR', 'dEpsilon', 'dTheta', 'dR1'])
v.decorate(title=['dR', 'dEpsilon', 'dTheta', 'dR1'])
```

### decorate()

Оформление графика: подписи, заголовки, легенда, сетка, сохранение в файл.

Сетка включается на всех оформляемых осях. Повторный вызов с
`legend=True` заменяет общую легенду, созданную предыдущим вызовом,
а не добавляет новую.

```python
def decorate(self, x_labels=None, y_labels=None, legend=False, title='',
             grid=True, show=True, file_name=None, close=False, ax=None,
             **kwargs):
    """
    Args:
        x_labels: подписи оси X
        y_labels: подписи оси Y
        legend: показать легенду
        title: заголовок графика; список — заголовок на каждый подграфик
        grid: показать сетку
        show: показать график
        file_name: имя файла для сохранения
        close: закрыть график после отображения
        ax (Axes | sequence[Axes], optional): оформляемые оси
    """
```
