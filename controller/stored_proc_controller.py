from flask import Blueprint, jsonify
from dao.app_dao import AppDAO

stored_proc_bp = Blueprint('stored_proc_bp', __name__)
dao = AppDAO()

@stored_proc_bp.route('/stats/avg-rating', methods=['GET'])
def get_avg_rating_proc():
    # Виклик процедури, яка викликає функцію (пункти 17-18)
    result = dao.call_statistics_proc()
    return jsonify({"avg_rating": float(result[0])}), 200

@stored_proc_bp.route('/admin/generate-tables', methods=['POST'])
def generate_tables():
    # Виклик процедури з КУРСОРОМ (пункт 25)
    try:
        dao.call_dynamic_cursor_proc()
        return jsonify({"message": "Динамічні таблиці створено через курсор!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500