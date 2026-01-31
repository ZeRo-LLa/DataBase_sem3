from flask import Blueprint, jsonify, request
from service.category_service import CategoryService

category_bp = Blueprint('category_bp', __name__)
service = CategoryService()

@category_bp.route('/categories', methods=['GET'])
def get_categories():
    categories = service.get_all_categories()
    # Перетворюємо об'єкти в список словників (це і є роль DTO)
    return jsonify([{'id': c.category_id, 'name': c.category_name} for c in categories])