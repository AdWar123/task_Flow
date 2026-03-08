from flask import Flask
from config import config

def create_app(config_name:str = 'default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    @app.context_processor
    def inject_app_name():
        return dict(app_name=app.config.get('APP_NAME', 'Task Flow'))
    from app.main import bp as main_bp
    app.register_blueprint(main_bp)
    return app

