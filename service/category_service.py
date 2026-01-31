from dao.category_dao import CategoryDAO

class CategoryService:
    def __init__(self):
        self.dao = CategoryDAO()

    def get_all_categories(self):
        return self.dao.find_all()

    def add_category(self, name):
        from domain.category import Category
        new_cat = Category(category_name=name)
        return self.dao.create(new_cat)