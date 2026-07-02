import cloudinary
import cloudinary.uploader
import resend
from flask import Flask

from config import Config

from Backend.main.home import home_bp
from Backend.admin.login import login_bp
from Backend.admin.dashboard import dashboard_bp
from Backend.admin.skills import skills_bp
from Backend.admin.profiles import profiles_bp
from Backend.admin.experiences import experiences_bp
from Backend.admin.projects import projects_bp
from Backend.admin.contacts import contacts_bp
from Backend.main.contact import contact_bp

def create_app():
    app = Flask(
        __name__,
        template_folder="Frontend",
        static_folder="Frontend",
        static_url_path="/static"
    )

    app.config.from_object(Config)
    app.secret_key = Config.SECRET_KEY

    cloudinary.config(
        cloud_name=Config.CLOUDINARY_CLOUD_NAME,
        api_key=Config.CLOUDINARY_API_KEY,
        api_secret=Config.CLOUDINARY_API_SECRET,
        secure=True
    )

    resend.api_key = Config.RESEND_API_KEY

    app.register_blueprint(home_bp)
    app.register_blueprint(login_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(skills_bp)
    app.register_blueprint(profiles_bp)
    app.register_blueprint(experiences_bp)
    app.register_blueprint(projects_bp)
    app.register_blueprint(contacts_bp)
    app.register_blueprint(contact_bp)

    return app


app = create_app()



if __name__ == "__main__":
    app.run(debug=True)
