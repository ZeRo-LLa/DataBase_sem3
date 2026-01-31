from flask import Flask
from controller.category_controller import category_bp
from controller.app_controller import app_bp
from controller.user_controller import user_bp


app = Flask(__name__)

app.register_blueprint(category_bp)
app.register_blueprint(app_bp) 
app.register_blueprint(user_bp)

if __name__ == '__main__':
    app.run(debug=True)