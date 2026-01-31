from flask import Blueprint, jsonify
from dao.user_dao import UserDAO

user_bp = Blueprint('user_bp', __name__)
user_dao = UserDAO()

@user_bp.route('/users/wishlist', methods=['GET'])
def get_wishlist():
    data = user_dao.get_users_with_apps()
    return jsonify(data), 200