from flask import Blueprint, jsonify, request
from service.app_service import AppService 

app_bp = Blueprint('app_bp', __name__)
app_service = AppService()

@app_bp.route('/apps', methods=['GET'])
def get_apps():
    apps = app_service.get_all_apps()
    return jsonify([vars(a) for a in apps]), 200

@app_bp.route('/categories/<int:cat_id>/apps', methods=['GET'])
def get_apps_by_category(cat_id):
    # Тест пункту 5 (M:1)
    apps = app_service.get_apps_by_category(cat_id)
    return jsonify([vars(a) for a in apps]), 200

@app_bp.route('/apps', methods=['POST'])
def add_app():
    data = request.get_json()
    app_service.create_app(data)
    return jsonify({"message": "App created"}), 201

@app_bp.route('/apps/<int:app_id>', methods=['PUT'])
def update_app(app_id):
    data = request.get_json()
    app_service.update_app(app_id, data)
    return jsonify({"message": "App updated"}), 200

@app_bp.route('/apps/<int:app_id>', methods=['DELETE'])
def delete_app(app_id):
    app_service.delete_app(app_id)
    return jsonify({"message": "App deleted"}), 200
@app_bp.route('/apps/init-dynamic-tables', methods=['POST'])
def init_tables():
    try:
        app_service.dao.call_dynamic_tables_proc() 
        return jsonify({"message": "Динамічні таблиці створено успішно"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500