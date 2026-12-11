from datetime import datetime


def parse_date(date_string: str) -> datetime:
    """Преобразует строку даты в объект datetime."""
    try:
        date = datetime.strptime(date_string, "%d.%m.%Y")
    except ValueError as error:
        raise ValueError(
            "Дата должна быть в формате DD.MM.YYYY."
        ) from error

    return date


def deadline_score(pass_date: str, deadline_date: str) -> int:
    """Определяет оценку с учётом даты сдачи работы."""
    pass_datetime = parse_date(pass_date)
    deadline_datetime = parse_date(deadline_date)

    if pass_datetime <= deadline_datetime:
        return 5

    delay_days = (pass_datetime - deadline_datetime).days
    weeks_late = (delay_days - 1) // 7 + 1
    score = 5 - weeks_late

    if score < 0:
        return 0

    return score


def late_list(grades: dict, deadline_date: str) -> list[str]:
    """Возвращает список студентов, сдавших работу после дедлайна."""
    deadline_datetime = parse_date(deadline_date)
    late_students = []

    for surname, pass_date in grades.items():
        pass_datetime = parse_date(pass_date)

        if pass_datetime > deadline_datetime:
            late_students.append(surname)

    late_students.sort()

    return late_students


def main() -> None:
    """Проверяет работу функций итогового задания."""
    print("Итоговая работа. Вариант 2.")
    print()

    print("Примеры из задания:")
    print(
        "01.09.2020 / 02.09.2020:",
        deadline_score("01.09.2020", "02.09.2020"),
    )
    print(
        "03.09.2020 / 02.09.2020:",
        deadline_score("03.09.2020", "02.09.2020"),
    )
    print(
        "31.12.2020 / 02.09.2020:",
        deadline_score("31.12.2020", "02.09.2020"),
    )

    grades = {
        "Иванов": "03.09.2020",
        "Петров": "01.09.2020",
    }

    print(
        "Сдали позже срока:",
        late_list(grades, "02.09.2020"),
    )

    print()
    print("Собственные примеры:")

    print(
        "10.09.2020 / 02.09.2020:",
        deadline_score("10.09.2020", "02.09.2020"),
    )

    more_grades = {
        "Сидоров": "10.09.2020",
        "Алексеев": "01.09.2020",
        "Кузнецов": "15.09.2020",
        "Белов": "02.09.2020",
    }

    print(
        "Сдали позже срока:",
        late_list(more_grades, "02.09.2020"),
    )

    try:
        deadline_score("2020-09-03", "02.09.2020")
    except ValueError as error:
        print("Проверка неправильной даты:", error)


if __name__ == "__main__":
    main()