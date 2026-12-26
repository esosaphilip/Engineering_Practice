import sqlite3

con = sqlite3.connect("books.db")
cur = con.cursor()

# 1. Create table safely (add IF NOT EXISTS so re-running doesn't crash)
cur.execute("CREATE TABLE IF NOT EXISTS book(id INTEGER PRIMARY KEY, title TEXT NOT NULL UNIQUE, author TEXT, pages INTEGER)")

# 2. Insert rows 
cur.executemany(
    "INSERT OR IGNORE INTO book (title, author, pages) VALUES (?, ?, ?)", [
        
        ('Things Fall Apart', 'Chinua Achebe', 209),
        ('Half of a Yellow Sun', 'Chimamanda Ngozi Adichie', 433),
        ('Weep Not, Child', 'Ngũgĩ wa Thiongo', 136)]
        
        )
con.commit()

# 3. Select all rows 
res = cur.execute("SELECT * FROM book")
print("All books:", res.fetchall())

# 4. Select pages >= 300 
res = cur.execute("SELECT title, pages FROM book WHERE pages >= 300")
print("300+ pages:", res.fetchall())

# 5. Update row 
cur.execute("UPDATE book SET pages = ? WHERE id = ?", (150, 3))
con.commit()
res = cur.execute("SELECT * FROM book")
print("After update:", res.fetchall())

# 6. Delete row and verify remaining rows
cur.execute("DELETE FROM book WHERE id = ?", (2,))
con.commit()
res = cur.execute("SELECT * FROM book")
print("After delete:", res.fetchall())


con.close()