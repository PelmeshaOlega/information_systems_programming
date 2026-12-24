# Программирование информационных систем

Репозиторий лабораторных работ по дисциплине
«Программирование информационных систем».

- Автор: Чернов Олег Павлович
- Группа: КИ25-20Б
- Вариант: 9

Содержание репозитория

- `task1.py` — обработка сведений об учебных занятиях.
- `lab3.py` — определение наследования и агрегации классов.
- `text.txt` — входные данные второй лабораторной работы.
- `graph.txt` — входные данные третьей лабораторной работы.
- `test_graph.py` — модульные тесты третьей лабораторной работы.
- `ais/` — документация информационной системы.
- `hooks/` — скрипты Git hooks.
- `.github/workflows/` — конфигурация автоматического тестирования.

Системные требования

- Python 3.12
- Git

## Скачивание репозитория

```bash
git clone https://github.com/PelmeshaOlega/information_systems_programming.git
cd information_systems_programming
```

Создание виртуального окружения

```bash
python -m venv venv
source venv/Scripts/activate
```

Команда активации приведена для Git Bash в Windows.

Установка инструментов анализа

```bash
python -m pip install ruff coverage
```

## Запуск второй лабораторной работы

```bash
python task1.py
```

Для чтения и вывода данных необходимо последовательно
выбрать пункты меню 3, 1 и 2. Для выхода — пункт 4.

Запуск третьей лабораторной работы

```bash
python lab3.py
```

Программа считывает связи между классами из файла graph.txt.

Модульное тестирование

В репозитории реализовано 11 модульных тестов для lab3.py
с использованием стандартной библиотеки unittest.

Тестируются функции:

- inheritance_or_aggregation()
- check_for_dependencies()

Запуск всех существующих тестов:

```bash
python -m unittest -v test_graph
```

Автоматическое выполнение тестов через GitHub Actions
происходит при push и pull request.

Результаты доступны во вкладке Actions на GitHub.

## Статический анализ — Ruff

Ручной запуск статического анализатора:

```bash
ruff check .
```

Расширенная проверка исходного кода:

```bash
ruff check . --select E,F
```

## Динамический анализ — Coverage.py

Анализ покрытия кода при выполнении третьей лабораторной:

```bash
python -m coverage run --branch lab3.py
```

Просмотр результатов:

```bash
python -m coverage report -m
```

Анализ покрытия кода при выполнении модульных тестов:

```bash
python -m coverage run --branch --source=lab3 -m unittest -v test_graph
python -m coverage report -m
```

Создание HTML-отчёта:

```bash
python -m coverage html
```

Результат сохраняется в файле htmlcov/index.html.

Профилирование — cProfile

Измерение времени выполнения функций программы:

```bash
python -m cProfile -s cumulative lab3.py
```

Все команды необходимо выполнять из корневой
директории репозитория.