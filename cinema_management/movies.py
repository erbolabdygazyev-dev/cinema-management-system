def _next_movie_id(movies):
    if not movies:
        return 1
    return max(movie["id"] for movie in movies) + 1


def add_movie(movies):
    title = input("Введите название фильма: ").strip()
    if not title:
        print("Ошибка: название фильма не должно быть пустым.")
        return

    genre = input("Введите жанр фильма: ").strip()
    if not genre:
        print("Ошибка: жанр фильма не должен быть пустым.")
        return

    duration_raw = input("Введите продолжительность (в минутах): ").strip()
    if not duration_raw.isdigit():
        print("Ошибка: продолжительность должна быть положительным числом.")
        return

    duration = int(duration_raw)
    if duration <= 0:
        print("Ошибка: продолжительность должна быть положительным числом.")
        return

    movie = {
        "id": _next_movie_id(movies),
        "title": title,
        "genre": genre,
        "duration": duration,
    }
    movies.append(movie)
    print(f"Фильм добавлен (ID: {movie['id']}).")


def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return

    print("\n--- Список фильмов ---")
    for movie in movies:
        print(
            f"ID: {movie['id']} | Название: {movie['title']} | "
            f"Жанр: {movie['genre']} | Длительность: {movie['duration']} мин."
        )


def delete_movie(movies):
    if not movies:
        print("Список фильмов пуст, удалять нечего.")
        return

    show_movies(movies)
    movie_id_raw = input("Введите ID фильма для удаления: ").strip()
    if not movie_id_raw.isdigit():
        print("Ошибка: ID должен быть положительным числом.")
        return

    movie_id = int(movie_id_raw)
    for i, movie in enumerate(movies):
        if movie["id"] == movie_id:
            removed = movies.pop(i)
            print(f"Фильм «{removed['title']}» (ID: {movie_id}) удалён.")
            return

    print(f"Фильм с ID {movie_id} не найден.")