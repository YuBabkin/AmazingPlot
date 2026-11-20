# AMAZING PLOT

Проект **amazing_plot** — удобная обёртка над matplotlib для анализа данных с поддержкой красивых тем оформления, эффекта неонового свечения и гибкой визуализации данных из DataFrame.

## Установка

```bash
git clone <URL-репозитория> && cd amazing_plot
poetry install
```

Или в стороннем проекте:

```bash
poetry add /путь/до/amazing_plot --path
# либо
pip install -e /путь/до/amazing_plot
```

## Быстрый старт

```python
from amazing_plot import *

# 1. Сгенерировать данные для примеров
# python3 -m example.generate_data

# 2. Прочитать CSV и выбрать тему
v = VisualiserBigData.read_csv('data/example_data.csv')
set_style('aqua')

# 3. Визуализировать
v.set_style(markersize=4, alpha=0.5)

v.plot(
    ['r', 'epsilon', 'theta'],
    ['dR', 'dEpsilon'],
    shared_ax='Y',
)
v.decorate(legend=True, show=True)
```

---

## 1. Темы оформления

Доступные темы (переключаются глобально через `set_style()`):

| Тема | Описание |
|---|---|
| `white` | Светлая, голубоватый фон |
| `aqua` | Аквамариновая |
| `mars` | Красноватая |
| `dark_space` | Тёмная, неоновые цвета, моноширинный шрифт |
| `contrast` | Чёрно-белая, высококонтрастная |
| `vacuum` | Белый фон, без осей и сетки, моноширинный шрифт, синие линии |

```python
from amazing_plot import set_style

set_style('dark_space')    # темная тема
set_style('vacuum')        # чистый лист
```

Цикл цветов линий задаётся отдельно через `set_cycle()` — именем готовой
палитры (`blue`, `neon`, `aqua`, `red`, `gray`), списком цветов, списком
словарей стилей или готовым `cycler.Cycler`:

```python
from amazing_plot import set_cycle

set_cycle('neon')
set_cycle(['black', 'gray', 'red'])
set_cycle([
    {'color': 'red',  'marker': '+', 'linestyle': '-'},
    {'color': 'blue', 'marker': 'o', 'linestyle': '--'},
])
```

![white](img/theme_white.png)
![aqua](img/theme_aqua.png)
![mars](img/theme_mars.png)
![dark_space](img/theme_dark_space.png)
![contrast](img/theme_contrast.png)
![vacuum](img/theme_vacuum.png)

---

## 2. Класс `VisualiserBigData`

Центральный класс для визуализации данных из `pd.DataFrame`.

### 2.1. Несколько кривых на одной оси

```python
v = VisualiserBigData(data)
v.plot('x_col', ['y1', 'y2'], shared_ax='Y')
v.decorate(title='Заголовок')
```

![Несколько кривых на одном графике](img/demo_visualiser_overlay.png)

### 2.2. Множественные подграфики

```python
v.plot(['x1', 'x2'], ['y1', 'y2'], labels=['A', 'B'], shared_ax='Y')
v.decorate(legend=True)
```

Параметр `shared_ax` определяет, по какой оси группировать подграфики: `'X'` или `'Y'`.

![Множественные подграфики](img/demo_visualiser_multiplot.png)

### 2.3. Группировка линий

```python
v.plot_by_group('x', 'y', gr_col='group')
v.decorate(legend=True)
```

![Группировка кривых по категориям](img/demo_visualiser_by_group.png)

### 2.4. Дискретная раскраска

Цвета групп можно задать явно через `colors` (по умолчанию — палитра `hsv`):

```python
v.plot_by_group('x', 'y', gr_col='group',
                colors=['red', 'green', 'blue'])
```

![Дискретная раскраска](img/demo_visualiser_by_group.png)

### 2.5. Точечный график с раскраской

```python
v.scatter_colored('x', 'y', colored_col='quality')
```

![Точечный график с раскраской](img/demo_scatter_colored.png)

### 2.6. Коробчатые диаграммы

```python
v.plot_box('group', ['dR', 'dEpsilon', 'dTheta', 'dR1'])
v.decorate(title=['dR', 'dEpsilon', 'dTheta', 'dR1'])
```

Значения колонки группировки откладываются по оси X, значения выбранных
колонок — по оси Y. Если передан список колонок, для каждой создаётся
отдельный подграфик.

![Коробчатые диаграммы](img/demo_visualiser_box.png)

### 2.7. Гистограммы

```python
v.set_hist_style(bins=25, alpha=0.5)
v.hist(['x', 'y', 'z'], shared_ax='X')  # все распределения на одной оси
v.hist(['x', 'y', 'z'], shared_ax='Y')  # подграфик на каждую колонку
v.decorate(legend=True)
```

Настройки (`bins`, `density`, `histtype`, `cumulative`, `log`, `stacked`,
`alpha`) хранятся в классе и задаются через `set_hist_style()`.

![Гистограммы](img/demo_visualiser_hist_sharedX.png)

### 2.8. Декорирование

```python
v.decorate(
    x_labels=['X'], y_labels=['Y'],
    legend=True,
    title='График',
    grid=True,
    show=True,
    file_name='img/plot.png',
    close=True,
)
```

---

## 3. Отдельные функции для быстрых построений

### 3.1. `plot_df`

```python
plot_df(data, 'x', 'y')
decorate_plot(title='Заголовок')
```

![Простой график](img/demo_standalone_plot_df.png)

### 3.2. `plot_dual` — двойная ось Y

```python
plot_dual(data, 'x', 'y1', 'y2', title='Двойная ось Y')
```

![График с двойной осью Y](img/demo_standalone_plot_dual.png)

### 3.3. `plot_with_group` — разделение по группам

```python
plot_with_group(data, 'x', 'y', 'cat')
```

![Разделение кривых по группам](img/demo_standalone_plot_with_group.png)

### 3.4. `plot_with_start_label` — подпись первой точки

```python
plot_with_start_label(data, 'x', 'y')
```

![Подпись первой точки](img/demo_standalone_start_label.png)

### 3.5. `multiplot_by_group` (отдельная функция)

```python
multiplot_by_group(data, ['x1', 'x2'], 'y', 'g', share=True)
decorate_plot(title='Заголовок')
```

![Множественные подграфики с группировкой](img/demo_standalone_multiplot_group.png)

### 3.6. `decorate_plot` — быстрое оформление

```python
decorate_plot(
    xlabel='X', ylabel='Y',
    title='Заголовок',
    legend=True, grid=True,
    show=True,
)
```

### 3.7. `set_limits` — синхронизация пределов осей

```python
set_limits(LIM_X=[[0, 10], [0, 5]], LIM_Y=[-1, 1])
```

---

## 4. Эффект неонового свечения

Графики отрисовываются с эффектом, имитирующим неоновую вывеску.

### Контекстный менеджер

```python
with use_amazing_plot():
    plt.plot(x, y, label='Линия')
    plt.legend()
    plt.show()
```

![Эффект неонового свечения](img/demo_glow_context.png)

### Патчер

```python
patcher = AmazingPatcher()
patcher.apply()
plt.plot(x, y, '+', label='Линия')
patcher.restore()
```

![Эффект свечения через AmazingPatcher](img/demo_glow_patcher.png)

---

## 5. Генерация данных для примеров

```bash
python3 -m example.generate_data
```

Создаёт `data/example_data.csv` (500 строк, 16 колонок) со структурой, полностью покрывающей все возможности визуализации: числовые ряды, категории, непрерывные признаки, временные метки.

---

## 6. Демонстрационные примеры

```bash
python3 -m example.demo
```

Собирает 20 изображений в `img/demo_*.png`, демонстрирующих все функции пакета.

---

## Зависимости

- Python ≥ 3.13
- matplotlib
- numpy
- pandas
- pyproject.toml (Poetry)
