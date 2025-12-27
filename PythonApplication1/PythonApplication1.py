from datetime import datetime, date

# --- База цифр для "электронного табло" ---
digits = {
    '0': [" *** ",
          "*   *",
          "*   *",
          "*   *",
          " *** "],
    '1': ["  *  ",
          " **  ",
          "  *  ",
          "  *  ",
          " *** "],
    '2': [" *** ",
          "*   *",
          "   * ",
          "  *  ",
          "*****"],
    '3': [" *** ",
          "*   *",
          "   **",
          "*   *",
          " *** "],
    '4': ["*   *",
          "*   *",
          "*****",
          "    *",
          "    *"],
    '5': ["*****",
          "*    ",
          "**** ",
          "    *",
          "**** "],
    '6': [" *** ",
          "*    ",
          "**** ",
          "*   *",
          " *** "],
    '7': ["*****",
          "    *",
          "   * ",
          "  *  ",
          "  *  "],
    '8': [" *** ",
          "*   *",
          " *** ",
          "*   *",
          " *** "],
    '9': [" *** ",
          "*   *",
          " ****",
          "    *",
          " *** "]
}

# --- Определение дня недели ---
def get_weekday(day, month, year):
    date_obj = datetime(year, month, day)
    weekdays = ["Понедельник", "Вторник", "Среда",
                "Четверг", "Пятница", "Суббота", "Воскресенье"]
    return weekdays[date_obj.weekday()]

# --- Проверка високосности ---
def is_leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

# --- Вычисление возраста ---
def get_age(day, month, year):
    today = date.today()
    age = today.year - year
    if (today.month, today.day) < (month, day):
        age -= 1
    return age

# --- Печать даты "электронным табло" ---
def print_big_date(day, month, year):
    s = f"{day:02d}{month:02d}{year:04d}"
    lines = ["", "", "", "", ""]
    for digit in s:
        for i in range(5):
            lines[i] += digits[digit][i] + "  "
    for line in lines:
        print(line)

# --- Основная программа ---
day = int(input("Введите день рождения: "))
month = int(input("Введите месяц рождения: "))
year = int(input("Введите год рождения: "))

print("\n--- Результаты ---")
print("День недели:", get_weekday(day, month, year))
print("Високосный год:", "Да" if is_leap_year(year) else "Нет")
print("Возраст:", get_age(day, month, year), "лет")

print("\nДата рождения в стиле электронного табло:\n")
print_big_date(day, month, year)
