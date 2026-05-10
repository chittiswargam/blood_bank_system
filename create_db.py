import sqlite3

# Connect to database (creates database.db if it doesn't exist)
con = sqlite3.connect("database.db")
cur = con.cursor()

# Create donors table with all required columns
cur.execute("""
CREATE TABLE IF NOT EXISTS donors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    blood TEXT NOT NULL,
    phone TEXT NOT NULL,
    alt_phone TEXT,
    email TEXT,
    address TEXT,
    gender TEXT
)
""")

con.commit()
con.close()
print("Database created successfully!")