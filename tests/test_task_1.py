import pytest
from src.task_1 import discriminant, solve, solve_2


@pytest.mark.parametrize(
    'a, b, c, expected',
    (
        (2, 1, 4, "корней нет"),
        (0, 0, 0, "один корень"),
        (1, 8, 15, "два различных корня"),
        ("dv", 4, 56, "не верные данные"),
        (4, "dv", 56, "не верные данные"),
        (7, 98, "jh", "не верные данные")
    )
)
def test_discriminant(a, b, c, expected):
    assert discriminant(a, b, c) == expected


@pytest.mark.parametrize(
    'a, expected',
    (
        ([[' ', 8]], 0),
        ([[' ', -1]], "время отрицательное значение"),
        ([[' ', 'sjks']], "время не числовое значение"),
        ([[' ', 10]], "не правильно распределено рабочее время"),
        ([['', 3], ['', 5.1]], "не правильно распределено рабочее время"),
        ([[' ', 5]], 3)
    )
)
def test_solve(a, expected):
    assert solve(a) == expected


@pytest.mark.parametrize(
    'a, b, expected',
    (
        ([3, 3], [2, 3], "заяц"),
        ([2, 3], [3, 3], "черепаха"),
        ([3, 3], [3, 3], "одинаково"),
        ([3, -3], [3, 3], "у зайца есть отрицательное значение"),
        ([3, 3], [3, 3, -3], "у черепахи есть отрицательное значение"),
        ([3, 'fjfb'], [3, 'jbfkj'], "у зайца неправильно указаны данные"),
        ([3, 3], [3, 'jbfkj'], "у черепахи неправильно указаны данные")
    )
)
def test_solve_2(a, b, expected):
    assert solve_2(a, b) == expected
