import sqlite3

DB_NAME = "blog.db"
conn = sqlite3.connect(DB_NAME)

# Видаляємо всі старі розділи, щоб вони не заважали
conn.execute("DELETE FROM sections")
conn.execute("DELETE FROM sqlite_sequence WHERE name='sections'")

# Вставляємо твої правильні назви
conn.executemany("""
    INSERT INTO sections (name, slug)
    VALUES (?, ?)""",
    [
        ("Maps", "maps"),
        ("Weapons", "weapons"),
        ("Modes", "modes")
    ]
)
conn.commit()
conn.close()
print("База успішно оновлена: Maps, Weapons, Modes додані!")