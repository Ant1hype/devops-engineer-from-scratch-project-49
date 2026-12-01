# Brain Games

## Статус проекта

### Hexlet tests and linter status:

[![Actions Status](https://github.com/Ant1hype/devops-engineer-from-scratch-project-49/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/Ant1hype/devops-engineer-from-scratch-project-49/actions)

[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=Ant1hype_devops-engineer-from-scratch-project-49&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=Ant1hype_devops-engineer-from-scratch-project-49)

[![Bugs](https://sonarcloud.io/api/project_badges/measure?project=Ant1hype_devops-engineer-from-scratch-project-49&metric=bugs)](https://sonarcloud.io/summary/new_code?id=Ant1hype_devops-engineer-from-scratch-project-49)

[![Code Smells](https://sonarcloud.io/api/project_badges/measure?project=Ant1hype_devops-engineer-from-scratch-project-49&metric=code_smells)](https://sonarcloud.io/summary/new_code?id=Ant1hype_devops-engineer-from-scratch-project-49)

[![Duplicated Lines (%)](https://sonarcloud.io/api/project_badges/measure?project=Ant1hype_devops-engineer-from-scratch-project-49&metric=duplicated_lines_density)](https://sonarcloud.io/summary/new_code?id=Ant1hype_devops-engineer-from-scratch-project-49)

Набор математических игр для тренировки мозга. Проект включает в себя пять различных игр, каждая из которых проверяет различные математические навыки.

### Доступные игры:

- **brain-even** — определение четных чисел
- **brain-calc** — вычисление результата арифметических выражений
- **brain-gcd** — нахождение наибольшего общего делителя
- **brain-progression** — поиск пропущенного числа в арифметической прогрессии
- **brain-prime** — определение простых чисел

## Зависимости

Проект использует следующие зависимости:

- **Python** >= 3.12
- **prompt** >= 0.4.1 — библиотека для ввода данных от пользователя

Для разработки также используется:
- **ruff** >= 0.12.10 — линтер

## Установка

### Требования

- Python 3.12 или выше
- [uv](https://github.com/astral-sh/uv) — пакетный менеджер Python

### Инструкция по установке

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd devops-engineer-from-scratch-project-49
```

2. Установите зависимости:
```bash
make install
```


3. Соберите пакет и установите его:
```bash
make build
make package-install
```

## Запуск

### Основная команда

Запуск приветственного экрана:
```bash
make brain-games
```

Или:
```bash
uv run brain-games
```

### Игры

#### brain-even
Определите, является ли число четным:
```bash
make brain-even
```
или
```bash
uv run brain-even
```

#### brain-calc
Вычислите результат арифметического выражения:
```bash
make brain-calc
```
или
```bash
uv run brain-calc
```

#### brain-gcd
Найдите наибольший общий делитель двух чисел:
```bash
make brain-gcd
```
или
```bash
uv run brain-gcd
```

#### brain-progression
Найдите пропущенное число в арифметической прогрессии:
```bash
make brain-progression
```
или
```bash
uv run brain-progression
```

#### brain-prime
Определите, является ли число простым:
```bash
make brain-prime
```
или
```bash
uv run brain-prime
```

## Примеры использования

### Пример игры brain-even

```
Welcome to the Brain Games!
May I have your name? Tirion
Hello, Tirion!
Answer "yes" if the number is even, otherwise answer "no".
Question: 15
Your answer:
no
Correct!
Question: 42
Your answer:
yes
Correct!
Question: 7
Your answer:
no
Correct!
Congratulations, Tirion!
```
[![asciicast](https://asciinema.org/a/5X4yi3h8pwXlaR2v.svg)](https://asciinema.org/a/5X4yi3h8pwXlaR2v)

### Пример игры brain-calc

```
Welcome to the Brain Games!
May I have your name? Tirion
Hello, Tirion!
What is the result of the expression?
Question: 5 + 3
Your answer:
8
Correct!
Question: 10 - 4
Your answer:
6
Correct!
Question: 7 * 2
Your answer:
14
Correct!
Congratulations, Tirion!
```
[![asciicast](https://asciinema.org/a/oH9OcSnCZQWYBrsk.svg)](https://asciinema.org/a/oH9OcSnCZQWYBrsk)

### Пример игры brain-gcd
```
Welcome to the Brain Games!
May I have your name? Tirion
Hello, Tirion!
Find the greatest common divisor of given numbers.
Question: 33 77
Your answer: 11
Correct!
Question: 43 84
Your answer: 1
Correct!
Question: 11 94
Your answer: 1
Correct!
Congratulations, Tirion
```
[![asciicast](https://asciinema.org/a/cgVrBd4dFjNucI9F.svg)](https://asciinema.org/a/cgVrBd4dFjNucI9F)

### Пример игры brain-prime
```
Welcome to the Brain Games!
May I have your name? Tirion
Hello, Tirion!
Answer "yes" if given number is prime. Otherwise answer "no".
Question: 5
Your answer: yes
Correct!
Question: 13
Your answer: yes
Correct!
Question: 86
Your answer: no
Correct!
Congratulations, Tirion
```
[![asciicast](https://asciinema.org/a/XghWL8pFmmWTG5Ff.svg)](https://asciinema.org/a/XghWL8pFmmWTG5Ff)

### Пример игры brain-progression
```
Welcome to the Brain Games!
May I have your name? Tirion
Hello, Tirion!
What number is missing in the progression?
Question: 15 24 33 42 51 .. 69
Your answer: 60
Correct!
Question: 38 41 44 .. 50 53 56 59 62 65
Your answer: 47
Correct!
Question: .. 29 39 49 59 69 79 89
Your answer: 19
Correct!
Congratulations, Tirion
```
[![asciicast](https://asciinema.org/a/TTCQgf1xAOrZMgOk.svg)](https://asciinema.org/a/TTCQgf1xAOrZMgOk)

## Структура команд

Проект использует Makefile для упрощения работы с командами:

| Команда | Описание |
|---------|----------|
| `make install` | Установка зависимостей проекта |
| `make brain-games` | Запуск приветственного экрана |
| `make brain-even` | Запуск игры brain-even |
| `make brain-calc` | Запуск игры brain-calc |
| `make brain-gcd` | Запуск игры brain-gcd |
| `make brain-progression` | Запуск игры brain-progression |
| `make brain-prime` | Запуск игры brain-prime |
| `make build` | Сборка пакета |
| `make package-install` | Установка собранного пакета |
| `make lint` | Проверка кода линтером |

## Структура проекта

```
brain_games/
├── __init__.py
├── games/         # Логика отдельных игр и общий движок
│   ├── calc.py
|   ├── cli.py
|   ├── constants.py
|   ├── game_engine.py
│   ├── even.py
│   ├── gcd.py
│   ├── prime.py
│   └── progression.py
└── scripts/            # Точки входа для запуска игр
    ├── ___init___.py
    ├── brain_even.py
    ├── brain_calc.py
    ├── brain_games.py
    ├── brain_gcd.py
    ├── brain_prime.py
    └── brain_progression.py
```