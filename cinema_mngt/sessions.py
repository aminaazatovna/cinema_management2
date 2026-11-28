from movies import show_movies
from halls import show_halls


def add_session(sessions, movies, halls):
    if not movies or not halls:
        print("Ошибка: сначала добавьте хотя бы один фильм и один кинозал.")
        return

    show_movies(movies)
    try:
        movie_id = int(input("Выберите ID фильма: "))
    except ValueError:
        print("Ошибка: введите числовой ID.")
        return

    movie = next((m for m in movies if m["id"] == movie_id), None)
    if not movie:
        print("Ошибка: фильм с таким ID не найден.")
        return

    show_halls(halls)
    try:
        hall_id = int(input("Выберите ID кинозала: "))
    except ValueError:
        print("Ошибка: введите числовой ID.")
        return

    hall = next((h for h in halls if h["id"] == hall_id), None)
    if not hall:
        print("Ошибка: кинозал с таким ID не найден.")
        return

    time = input("Введите время сеанса (например, 19:30): ")
    try:
        price = float(input("Введите цену билета: "))
        if price < 0:
            print("Ошибка: цена не может быть отрицательной.")
            return
    except ValueError:
        print("Ошибка: введите корректную цену.")
        return

    session_id = 1 if not sessions else sessions[-1]["id"] + 1
    sessions.append({
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "time": time,
        "price": price
    })
    print(f"Сеанс создан (ID: {session_id}).")


def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Расписание сеансов пусто.")
        return
    print("\n--- Расписание сеансов ---")
    for s in sessions:
        movie = next((m["title"] for m in movies if m["id"] == s["movie_id"]), "Удалённый фильм")
        hall = next((h["name"] for h in halls if h["id"] == s["hall_id"]), "Неизвестный зал")
        print(f"ID: {s['id']} | Фильм: {movie} | Зал: {hall} | Время: {s['time']} | Цена: {s['price']} сом")

























        g