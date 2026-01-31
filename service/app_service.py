from dao.app_dao import AppDAO
from domain.app_model import AppModel

class AppService:
    def __init__(self):
        self.dao = AppDAO()

    def get_all_apps(self):
        return self.dao.find_all()

    def get_apps_by_category(self, category_id):
        return self.dao.find_by_category(category_id)

    def create_app(self, data):
        if data.get('rating') and (data['rating'] < 0 or data['rating'] > 5):
            raise ValueError("Рейтинг має бути від 0 до 5")
            
        new_app = AppModel(
            app_name=data.get('app_name'),
            category_id=data.get('category_id'),
            rating=data.get('rating'),
            price=data.get('price')
        )
        return self.dao.create(new_app)

    def update_app(self, app_id, data):
        updated_app = AppModel(
            app_name=data.get('app_name'),
            rating=data.get('rating'),
            price=data.get('price')
        )
        return self.dao.update(app_id, updated_app)

    def delete_app(self, app_id):
        return self.dao.delete(app_id)