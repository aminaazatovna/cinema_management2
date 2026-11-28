def add_movie(movies):
    title = input("Введите название фильма: ")
    genre = input("Введите жанр: ")
    try:
        duration = int(input("Введите длительность (в минутах): "))
        if duration <= 0:
            print("Ошибка: длительность должна быть больше нуля.")
            return
    except ValueError:
        print("Ошибка: введите число.")
        return

    movie_id = 1 if not movies else movies[-1]["id"] + 1
    movies.append({
        "id": movie_id,
        "title": title,
        "genre": genre,
        "duration": duration
    })
    print(f"Фильм '{title}' успешно добавлен (ID: {movie_id}).")


def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return
    print("\n--- Список фильмов ---")
    for movie in movies:
        print(f"ID: {movie['id']} | {movie['title']} ({movie['genre']}, {movie['duration']} мин.)")


def delete_movie(movies):
    show_movies(movies)
    if not movies:
        return
    try:
        movie_id = int(input("Введите ID фильма для удаления: "))
    except ValueError:
        print("Ошибка: введите корректный ID.")
        return

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print(f"Фильм '{movie['title']}' удалён.")
            return
    print("Ошибка: фильм с таким ID не найден.")