from flask import Blueprint
import datetime

bp = Blueprint('main', __name__)

from app.main import routes

@bp.app_context_processor
def inject_year():
    return {'current_year': datetime.datetime.now().year}

