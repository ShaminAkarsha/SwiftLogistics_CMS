from flask import Flask
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.serving import run_simple
from config import Config
from models.client import db
from soap.cms_service import wsgi_app

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Combine Flask with SOAP only (no REST)
application = DispatcherMiddleware(app, {
    '/soap': wsgi_app
})

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # create tables if not exist
    run_simple('0.0.0.0', 5004, application)
