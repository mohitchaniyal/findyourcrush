# from run import flask_app
from flask import render_template

def register_route(app,db):
    @app.route("/")
    def hello_world():
        return render_template("base.html",data={"Login":['A',"b","c"],"Text":['X',"Y"],'Anil':['Movies',"Images"]},loged_in=False,login_show_up=[{"name":"mohit","review":"dash dahs dhas adhads asdhasd hadsahads"},{"name":"Rohit","review":"dash dahs dhas adhads asdhasd hadsahads"}])

