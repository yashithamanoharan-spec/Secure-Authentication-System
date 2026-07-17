from flask import Flask
from config import Config
from database import db

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

from models import User
from routes.user import user

app.register_blueprint(user)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return """
    <h1>Secure Authentication System</h1>

    <a href="/register">Register</a><br><br>

    <a href="/login">Login</a>
    """

if __name__ == "__main__":
    app.run(debug=True)