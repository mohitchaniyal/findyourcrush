from flask import Flask
from  flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv
import os
import sys


db=SQLAlchemy()

def create_app():
    load_dotenv(sys.path[0]+'/.env',override=True) 

    app=Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI']= os.getenv(
        'DATABASE_URL'
    )
    db.init_app(app)
    from routes import register_route
    register_route(app,db)
    
    migrate=Migrate(app,db)

    return app

