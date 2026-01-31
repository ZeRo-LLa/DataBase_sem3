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
    

    def call_statistics_proc(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.callproc('ShowGlobalStatistics')
        
        result = []
        for res in cursor.stored_results():
            result.append(res.fetchone())
        
        cursor.close()
        conn.close()
        return result[0] if result else None
    def call_dynamic_cursor_proc(self):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.callproc('CreateDynamicTablesWithRandomColumns')
            conn.commit()  # БЕЗ ЦЬОГО ТАБЛИЦІ НЕ СТВОРЯТЬСЯ
        except Exception as e:
            print(f"Помилка в DAO: {e}")
            raise e
        finally:
            cursor.close()
            conn.close()