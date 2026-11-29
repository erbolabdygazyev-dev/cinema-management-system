def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if name == "":
        print("Ошибка: название зала не должно быть пустым!")
        return

    rows_str = input("Введите количество рядов: ")
    seats_str = input("Введите количество мест в каждом ряду: ")

    if not rows_str.isdigit() or not seats_str.isdigit():
        print("Ошибка: количество рядов и мест должно быть положительным числом!")
        return

    rows = int(rows_str)
    seats_per_row = int(seats_str)

    if rows <= 0 or seats_per_row <= 0:
        print("Ошибка: количество рядов и мест должно быть больше нуля!")
        return

    hall = {
        "id": len(halls) + 1,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(hall)
    print(f"Зал '{name}' успешно добавлен!")


def show_halls(halls):
    if len(halls) == 0:
        print("Залов пока нет.")
        return

    print("\nСписок залов:")
    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(f"ID: {hall['id']} | {hall['name']} | Рядов: {hall['rows']}, мест в ряду: {hall['seats_per_row']} | Вместимость: {capacity}")
