from movies import add_movie, show_movies, delete_movie
from halls import add_hall, show_halls
from sessions import add_session, show_sessions
from bookings import add_booking, show_bookings, cancel_booking


def main():
    movies = []
    halls = []
    sessions = []
    bookings = []

    while True:
        print("\n1. +фильм  2. Фильмы  3. -фильм")
        print("4. +зал    5. Залы")
        print("6. +сеанс  7. Сеансы")
        print("8. +бронь  9. Брони   10. -бронь")
        print("0. Выход")

        choice = input("> ").strip()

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
            add_booking(bookings, sessions, halls)
        elif choice == "9":
            show_bookings(bookings, sessions)
        elif choice == "10":
            cancel_booking(bookings)
        elif choice == "0":
            break
        else:
            print("Неверно")


if __name__ == "__main__":
    main()