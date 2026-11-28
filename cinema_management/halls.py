def add_hall(halls):
    name = input("Введите название зала: ").strip()
    rows = int(input("Введите количество рядов: "))
    seats_per_row = int(input("Введите количество мест в ряду: "))

    new_id = max((hall["id"] for hall in halls), default=0) + 1
    hall = {
        "id": new_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(hall)
    print(f"Кинозал '{name}' добавлен!")
