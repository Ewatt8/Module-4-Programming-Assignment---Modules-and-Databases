# 16.4
# Run "pip install sqlalchemy" in terminal
import sqlite3
import csv
from sqlalchemy import create_engine, text

# Create/connect to database file
conn = sqlite3.connect('books.db')

# Get a cursor (like an iterator for database operations)
cursor = conn.cursor()

# Drop old table if running multiple times (clean slate) 
cursor.execute('DROP TABLE IF EXISTS books')

# Create the table with our three fields
cursor.execute('''
    CREATE TABLE books (
        title TEXT,
        author TEXT,
        year INTEGER
    )
''')

# Important: Save changes before closing 
conn.commit()

# Close when done 
conn.close()

print("Database created!")

# 16.5
conn = sqlite3.connect('books.db')
cursor = conn.cursor()

# Open the CSV file we read in previous file-handling chapters 
csv_file = open('books2.csv', 'r', encoding='utf-8')

reader = csv.DictReader(csv_file)

# Loop through each row (you know this from list iteration)
for row in reader:
    title = row['title'] 
    author = row['author'] 
    year = int(row['year']) 
        
    cursor.execute(
        'INSERT INTO books VALUES (?, ?, ?)',
        (title, author, year)
    )

# Clean up 
conn.commit()
csv_file.close()
conn.close()

print("Data imported successfully!")

# 16.8

conn = sqlite3.connect('books.db')

cursor = conn.cursor()

cursor.execute(
    "SELECT title FROM books ORDER BY title ASC"
)

rows = cursor.fetchall()

for row in rows:
    print(row[0])
    
conn.close()