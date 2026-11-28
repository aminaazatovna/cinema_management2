def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if not name:
        print("Ошибка: название зала не может быть пустым.")
        return


    try:
        rows = int(input("Введите количество рядов: "))
        seats = int(input("Введите количество мест в ряду: "))
        if rows <= 0 or seats <= 0:
            print("Ошибка: числа должен быть больше нуля.")
            return
    except ValueError:
        print("Ошибка: введите целое число.")
        return

    hall_id = 1 if not halls else halls[-1]["id"] + 1 
    halls.append({
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats": seats
    })      
    print(f"Кинозал '{name}' успешно добавлен (ID: {hall_id}).")


def show_halls(halls):
    if not halls:
        print("Список кинозалов пуст.")
        return
    print("\n--- Список кинозалов ---")
    for hall in halls:
        total = hall ["rows"] * hall["seats"]
        print(
            f"ID: {hall['id']} | {hall['name']} | "
            f"Рядом: {hall['rows']}, мест в ряду: {hall['seats']} (Всего: {total})"
        )    

def main():
    halls = []
    while True:
        print("\n=== Меню управление кинотеатром ===")
        print("1. Добавить кинозал")
        print("2. Показать все кинозалы")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            add_hall(halls)
        elif choice =="2":
            show_halls(halls)
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Ошибка: выберите пункт 1, 2 или 0")

if __name__ == "__name__":
    main()                    
