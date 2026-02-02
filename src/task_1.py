def discriminant(a, b, c):
    data = [a, b, c]
    for d in data:
        if isinstance(d, (int, float)):
            continue
        else:
            return "не верные данные"
    discriminant = b**2 - 4*a*c
    if discriminant < 0:
        return "корней нет"
    elif discriminant == 0:
        return "один корень"
    else:
        return "два различных корня"


def solve(todo_list: list, workday: float = 8):
    worktime = 0.0
    for work, time in todo_list:
        if isinstance(time, (int, float)):
            if time < 0:
                return "время отрицательное значение"
            worktime += time
        else:
            return "время не числовое значение"
    if worktime > workday:
        return "не правильно распределено рабочее время"
    return workday - worktime


def solve_2(hare_distances: list, turtle_distances: list):
    hare_all = 0
    for sum in hare_distances:
        if isinstance(sum, (int, float)):
            if sum >= 0:
                hare_all += sum
            else:
                return "у зайца есть отрицательное значение"
        else:
            return "у зайца неправильно указаны данные"
    turtle_all = 0
    for summ in turtle_distances:
        if isinstance(summ, (int, float)):
            if summ >= 0:
                turtle_all += summ
            else:
                return "у черепахи есть отрицательное значение"
        else:
            return "у черепахи неправильно указаны данные"
    if hare_all < turtle_all:
        result = "черепаха"
    elif hare_all > turtle_all:
        result = "заяц"
    else:
        result = "одинаково"
    return result
