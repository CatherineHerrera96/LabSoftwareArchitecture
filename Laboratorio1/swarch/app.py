import time
from flask import Flask
from sqlalchemy.exc import OperationalError

from config import DB_CONFIG
from models.grade import db
from controllers.grade_controller import grade_bp

app = Flask(__name__)
app.config.update(DB_CONFIG)

db.init_app(app)
app.register_blueprint(grade_bp)

def create_tables_with_retry(max_retries=30, delay_seconds=2):
    with app.app_context():
        for i in range(max_retries):
            try:
                db.create_all()
                print("✅ DB lista. Tablas creadas/verificadas.")
                return
            except OperationalError as e:
                print(f"⏳ DB no lista aún ({i+1}/{max_retries}). Reintentando en {delay_seconds}s...")
                time.sleep(delay_seconds)
        # Si agotó intentos, levanta el error real
        raise

if __name__ == '__main__':
    create_tables_with_retry()
    app.run(host='0.0.0.0', port=5000, debug=True)