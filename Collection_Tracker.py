import sqlite3

def connect():
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            director TEXT,
            genre TEXT,
            year INTEGER,
            rating REAL,
            hero TEXT
        )
    """)
    conn.commit()
    conn.close()


# === ADD MOVIE ===
def add_movie():
    title = input("Enter movie title: ")
    director = input("Enter director name: ")
    genre = input("Enter genre: ")
    hero = input("Enter hero name: ")
    year = int(input("Enter release year: "))
    rating = float(input("Enter your rating (e.g. 8.5): "))

    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO movies (title, director, genre, year, rating, hero)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (title, director, genre, year, rating, hero))

    conn.commit()
    conn.close()
    print(" Movie added successfully!")


# === VIEW MOVIES ===
def view_movies():
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM movies")
    movies = cursor.fetchall()
    conn.close()

    if not movies:
        print(" No movies found.")
    else:
        print("\n Your Movie Collection:")
        for movie in movies:
            print(f"ID: {movie[0]}, Title: {movie[1]}, Director: {movie[2]}, "
                  f"Genre: {movie[3]}, Year: {movie[4]}, Rating: {movie[5]}, Hero: {movie[6]}")


# === SEARCH MOVIES ===
def search_movies():
    keyword = input("Enter title/director/genre/hero to search: ")
    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM movies 
        WHERE title LIKE ? OR director LIKE ? OR genre LIKE ? OR hero LIKE ?
    """, ('%'+keyword+'%', '%'+keyword+'%', '%'+keyword+'%', '%'+keyword+'%'))

    results = cursor.fetchall()
    conn.close()

    if not results:
        print("No matching movies found.")
    else:
        print("\nSearch Results:")
        for movie in results:
            print(f"ID: {movie[0]}, Title: {movie[1]}, Director: {movie[2]}, "
                  f"Genre: {movie[3]}, Year: {movie[4]}, Rating: {movie[5]}, Hero: {movie[6]}")


# === UPDATE MOVIE RATING ===
def update_movie():
    movie_id = int(input("Enter ID of the movie to update: "))
    new_rating = float(input("Enter new rating: "))

    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE movies SET rating = ? WHERE id = ?", (new_rating, movie_id))

    if cursor.rowcount == 0:
        print(" Movie not found.")
    else:
        print("Movie rating updated.")
    conn.commit()
    conn.close()


# === DELETE MOVIE ===
def delete_movie():
    movie_id = int(input("Enter ID of the movie to delete: "))

    conn = sqlite3.connect("movies.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM movies WHERE id = ?", (movie_id,))

    if cursor.rowcount == 0:
        print("Movie not found.")
    else:
        print(" Movie deleted.")

    conn.commit()
    conn.close()


