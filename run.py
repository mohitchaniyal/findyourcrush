from app import create_app
from flask import render_template


flask_app=create_app()


flask_app.run(debug=True)