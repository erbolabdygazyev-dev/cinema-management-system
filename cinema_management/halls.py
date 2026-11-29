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


def show_halls(halls):
    if len(halls) == 0:
        print("Залов пока нет.")
        return

    print("\nСписок залов:")
    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(f"ID: {hall['id']} | {hall['name']} | Рядов: {hall['rows']}, мест в ряду: {hall['seats_per_row']} | Вместимость: {capacity}")
