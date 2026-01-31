from config import get_db_connection
from domain.category import Category

class CategoryDAO:
    def find_all(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT category_id, category_name FROM categories")
        rows = cursor.fetchall()
        categories = [Category(row[0], row[1]) for row in rows]
        cursor.close()
        conn.close()
        return categories

    def create(self, category):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO categories (category_name) VALUES (%s)", (category.category_name,))
        conn.commit()
        cursor.close()
        conn.close()