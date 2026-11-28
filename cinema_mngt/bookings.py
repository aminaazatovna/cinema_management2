from sessions import show_sessions


def book_seat(bookings, sessions, movies, halls):
    if not sessions:
        print("Ошибка: нет доступных сеансов для бронирования.")
        return

    show_sessions(sessions, movies, halls)
    try:
        session_id = int(input("Введите ID сеанса: "))
    except ValueError:
        print("Ошибка: введите числовой ID.")
        return

    session = next((s for s in sessions if s["id"] == session_id), None)
    if not session:
        print("Ошибка: сеанс не найден.")
        return

    hall = next((h for h in halls if h["id"] == session["hall_id"]), None)
    if not hall:
        print("Ошибка: зал для этого сеанса не найден.")
        return

    try:
        row = int(input(f"Введите номер ряда (1-{hall['rows']}): "))
        seat = int(input(f"Введите номер места (1-{hall['seats']}): "))
    except ValueError:
        print("Ошибка: ряд и место должны быть числами.")
        return

    if not (1 <= row <= hall["rows"] and 1 <= seat <= hall["seats"]):
        print("Ошибка: такого места не существует в этом зале.")
        return

    for b in bookings:
        if b["session_id"] == session_id and b["row"] == row and b["seat"] == seat:
            print("Ошибка: это место уже забронировано!")
            return

    customer = input("Введите имя клиента: ")
    booking_id = 1 if not bookings else bookings[-1]["id"] + 1
    bookings.append({
        "id": booking_id,
        "session_id": session_id,
        "row": row,
        "seat": seat,
        "customer": customer
    })
    print(f"Место успешно забронировано! Номер брони: {booking_id}")


def show_bookings(bookings, sessions, movies):
    if not bookings:
        print("Активных бронирований нет.")
        return
    print("\n--- Список бронирований ---")
    for b in bookings:
        session = next((s for s in sessions if s["id"] == b["session_id"]), None)
        if session:
            movie_title = next((m["title"] for m in movies if m["id"] == session["movie_id"]), "Неизвестно")
            time = session["time"]
        else:
            movie_title = "Сеанс удалён"
            time = "-"
        print(f"ID брони: {b['id']} | Клиент: {b['customer']} | Фильм: {movie_title} ({time}) | Ряд: {b['row']}, Место: {b['seat']}")


def cancel_booking(bookings, sessions, movies):
    show_bookings(bookings, sessions, movies)
    if not bookings:
        return
    try:
        booking_id = int(input("Введите ID брони для отмены: "))
    except ValueError:
        print("Ошибка: введите числовой ID.")
        return

    for b in bookings:
        if b["id"] == booking_id:
            bookings.remove(b)
            print("Бронирование успешно отменено.")
            return
    print("Ошибка: бронь с таким ID не найдена.")