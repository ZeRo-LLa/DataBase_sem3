from config import get_db_connection
from domain.app_model import AppModel

class AppDAO:
    def find_all(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT app_id, app_name, category_id, rating, price FROM apps")
        rows = cursor.fetchall()
        apps = [AppModel(*row) for row in rows]
        cursor.close()
        conn.close()
        return apps

    def find_by_category(self, category_id):
        # Реалізація пункту 5: вивід даних зі сторони зв’язку M:1
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT app_id, app_name, category_id, rating, price FROM apps WHERE category_id = %s", (category_id,))
        rows = cursor.fetchall()
        apps = [AppModel(*row) for row in rows]
        cursor.close()
        conn.close()
        return apps

    def create(self, app):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO apps (app_name, category_id, rating, price) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (app.app_name, app.category_id, app.rating, app.price))
        conn.commit()
        cursor.close()
        conn.close()

    def update(self, app_id, app):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "UPDATE apps SET app_name=%s, rating=%s, price=%s WHERE app_id=%s"
        cursor.execute(query, (app.app_name, app.rating, app.price, app_id))
        conn.commit()
        cursor.close()
        conn.close()

    def delete(self, app_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM apps WHERE app_id = %s", (app_id,))
        conn.commit()
        cursor.close()
        conn.close()