import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = 'secret_key_here'
DB_PATH = os.path.join(BASE_DIR, 'instance', 'users.db')
MODEL_PATH = os.path.join(BASE_DIR, 'data', 'model.pickle')

SENDER_EMAIL = 'maternacareai@gmail.com'
SENDER_PASSWORD = 'zrol wsnd huda jxej'
