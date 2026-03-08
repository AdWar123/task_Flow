from flask import render_template
from app.main import bp
import datetime

@bp.route('/about')
def about():
    return render_template('main/about.html')

@bp.app_errorhandler(404)
def page_not_found(e):
    return render_template('main/404.html'), 404

@bp.route('/')
@bp.route('/index')
def index() -> str:
    '''Отображение лендинг страницу'''
    return render_template('main/index.html', title='Главная')