from flask import Flask

def create_app():
    app = Flask(__name__)

    # Importamos y registramos las rutas existentes y la nueva de usuarios
    from app.routes.base import base_bp
    from app.routes.post import post_bp
    from app.routes.user_routes import user_bp # Esta es la que crearemos
    
    app.register_blueprint(base_bp)
    app.register_blueprint(post_bp)
    app.register_blueprint(user_bp)

    return app