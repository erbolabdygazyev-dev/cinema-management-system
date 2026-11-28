def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if not name:
        print("Ошибка: название зала не может быть пустым.")
        return

    rows_input = input("Введите количество рядов: ").strip()
    seats_input = input("Введите количество мест в ряду: ").strip()

    if not rows_input.isdigit() or not seats_input.isdigit():
        print("Ошибка: количество рядов и мест должно быть положительным числом.")
        return

    rows = int(rows_input)
    seats_per_row = int(seats_input)

    if rows <= 0 or seats_per_row <= 0:
        print("Ошибка: количество рядов и мест должно быть больше нуля.")
        return

    new_id = max((hall["id"] for hall in halls), default=0) + 1
    hall = {
        "id": new_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(hall)
    print(f"Кинозал '{name}' (ID: {new_id}) успешно добавлен!")
