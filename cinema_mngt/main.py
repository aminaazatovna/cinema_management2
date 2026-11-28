from movies import add_movie, show_movies, delete_movie
from halls import add_hall, show_halls
from sessions import add_session, show_sessions
from bookings import book_seat, show_bookings, cancel_booking


def main():
    movies = []
    halls = []
    sessions = []
    bookings = []

    while True:
        print("Cinema management")
        print("1. Добавить фильм")
        print("2. Показать фильмы")
        print("3. Удалить фильм")
        print("4. Добавить кинозал")
        print("5. Показать кинозалы")
        print("6. Создать сеанс")
        print("7. Показать расписание")
        print("8. Забронировать место")
        print("9. Показать бронирования")
        print("10. Отменить бронирование")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            add_movie(movies)
        elif choice == "2":
            show_movies(movies)
        elif choice == "3":
            delete_movie(movies)
        elif choice == "4":
            add_hall(halls)
        elif choice == "5":
            show_halls(halls)
        elif choice == "6":
            add_session(sessions, movies, halls)
        elif choice == "7":
            show_sessions(sessions, movies, halls)
        elif choice == "8":
            book_seat(bookings, sessions, movies, halls)
        elif choice == "9":
            show_bookings(bookings, sessions, movies)
        elif choice == "10":
            cancel_booking(bookings, sessions, movies)
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Ошибка: неверный пункт меню. Выберите число от 0 до 10.")


if __name__ == "__main__":
    main()
