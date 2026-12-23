"""Starter/academic student database demo using sqlite3. Run: python main.py"""
import sqlite3


def main():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, course TEXT)")
    # Create
    cur.execute("INSERT INTO students (name, course) VALUES (?, ?)", ("Arish", "ECE"))
    conn.commit()
    # Read
    for row in cur.execute("SELECT id, name, course FROM students"):
        print(row)
    # Update
    cur.execute("UPDATE students SET course = ? WHERE name = ?", ("Electronics", "Arish"))
    conn.commit()
    # Delete (demo row cleanup is left to the user; uncomment to try)
    # cur.execute("DELETE FROM students WHERE name = ?", ("Arish",))
    # conn.commit()
    conn.close()


if __name__ == "__main__":
    main()
