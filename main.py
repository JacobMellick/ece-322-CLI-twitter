from states.start_states import start
import sys
import sqlite3
import os


def main():
    # Check if the command line arguments include the expected file
    if len(sys.argv) < 2:
        print("Error: No database file provided.")
        sys.exit(1)

    db_file = sys.argv[1]

    # Check if the file exists and can be opened with sqlite3
    if not os.path.isfile(db_file):
        print(f"Error: The file '{db_file}' does not exist.")
        sys.exit(1)

    try:
        # Try to open the database to check if it's a valid SQLite file
        with sqlite3.connect(db_file) as conn:
            conn.cursor().execute("SELECT name FROM sqlite_master LIMIT 1")
    except sqlite3.DatabaseError:
        print(f"Error: The file '{db_file}' is not a valid SQLite database.")
        sys.exit(1)

    # If the check passes, proceed with start()
    start()


if __name__ == "__main__":
    main()
