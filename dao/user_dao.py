from config import get_db_connection

class UserDAO:
    def get_users_with_apps(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT u.username, a.app_name 
            FROM user u
            JOIN user_app_wishlist uaw ON u.id = uaw.user_id
            JOIN apps a ON uaw.app_id = a.app_id
        """
        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result