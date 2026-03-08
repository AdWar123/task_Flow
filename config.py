import os
from dotenv import load_dotenv

load_dotenv()
class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'you-will-never-guess')
    APP_NAME = os.getenv('APP_NAME', 'TaskFlow')

class DevelopmentConfig(Config):
    '''
    Конфигурация локальной разработки
    '''

    # ? включает интерактивный отладчик и режим
    # ? автоматической перезагрузки при изменении кода
    DEBUG = True


class TestingConfig(Config):
    '''
    Конфигурация тестирования
    '''
    TESTING = True


class ProductionConfig(Config):
    '''
    Конфигурация Продакшена
    '''


config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
