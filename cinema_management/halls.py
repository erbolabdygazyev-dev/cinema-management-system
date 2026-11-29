def add_hall(halls):
    name = input("Введите название зала: ")
    rows = int(input("Введите количество рядов: "))
    seats_per_row = int(input("Введите количество мест в каждом ряду: "))

    hall = {
        "id": len(halls) + 1,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(hall)
    print("Зал добавлен!")
