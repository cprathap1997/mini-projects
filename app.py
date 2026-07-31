from app import create_app
from flask_mail import Mail
mail = Mail()
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)

