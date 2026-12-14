import sqlite3


class TriangleDatabase:
    """Класс для работы с БД SQLite."""
    def __init__(self, db_name=":memory:"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS triangles (
                side1 REAL, side2 REAL, side3 REAL,
                triangle_type TEXT, error_message TEXT,
                PRIMARY KEY (side1, side2, side3)
            )
        ''')
        self.conn.commit()

    def add(self, a, b, c, tri_type, error):
        self.cursor.execute(
            "INSERT OR REPLACE INTO triangles VALUES (?, ?, ?, ?, ?)",
            (float(a), float(b), float(c), tri_type, error)
        )
        self.conn.commit()

    def get(self, a, b, c):
        self.cursor.execute(
            "SELECT * FROM triangles WHERE side1=? AND side2=? AND side3=?",
            (float(a), float(b), float(c))
        )
        return self.cursor.fetchone()

    def delete(self, a, b, c):
        self.cursor.execute(
            "DELETE FROM triangles WHERE side1=? AND side2=? AND side3=?",
            (float(a), float(b), float(c))
        )
        self.conn.commit()

    def close(self):
        self.conn.close()