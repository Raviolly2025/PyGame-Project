# database.py
# Database handler for the "Who Will Answer?" game
# Manages saving player results and retrieving the leaderboard.

import sqlite3
from datetime import datetime

# Connect to the local SQLite database file
# If the file doesn't exist, it will be created automatically
conn = sqlite3.connect('game_results.db')
cursor = conn.cursor()

# Create the 'results' table if it doesn't already exist
# Stores: student name, score, and timestamp of the game
cursor.execute('''
    CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Unique ID for each record
        student_name TEXT,                     -- Name of the student
        score INTEGER,                         -- Final score in the game
        date TEXT                              -- Timestamp of the game session
    )
''')

# Save the changes to the database
conn.commit()


def save_result(selected_student, score):
    """
    Saves the result of a game session to the database.

    Args:
        selected_student (Student): The student who played (has a .name attribute)
        score (int): The final score achieved in the game
    """
    # Get current date and time as a formatted string
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Insert the new result into the database
    cursor.execute('''
        INSERT INTO results (student_name, score, date)
        VALUES (?, ?, ?)
    ''', (selected_student.name, score, date_str))
    
    # Commit the transaction to save it permanently
    conn.commit()


def get_leaderboard():
    """
    Retrieves the top 10 highest scores from the database, sorted in descending order.

    Returns:
        list of tuples: Each tuple contains (student_name: str, score: int)
                        Example: [("Amina", 8), ("Elvin", 7), ...]
    """
    cursor.execute('''
        SELECT student_name, score 
        FROM results 
        ORDER BY score DESC 
        LIMIT 10
    ''')
    return cursor.fetchall()


# Note: The connection (conn) will be closed in the main game file when the program exits.