from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)

# Import the routes after creating app and db
from routes.memory_routes import init_memory_routes
memory_bp = init_memory_routes(db)
app.register_blueprint(memory_bp)

# Create all tables
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
 