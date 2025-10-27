import sqlite3
import pandas as pd
 
# Connect to SQLite (creates a local file)
conn = sqlite3.connect("students.db")
 
# Create a table
conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER,
    grade TEXT
)
""")
 
# Insert data
data = [
    (1, "Simeen", 90, "A"),
    (2, "Adil", 75, "B"),
    (3, "Sonam", 85, "A")
]
conn.executemany("INSERT OR IGNORE INTO students VALUES (?, ?, ?, ?)", data)
conn.commit()

#Query and display data 
df = pd.read_sql_query("SELECT * FROM students", conn)
print(df)
conn.close()