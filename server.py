from flask import Flask,render_template,jsonify,request,Response
from flask_restful import Resource, Api

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("base.html",data={"Login":['A',"b","c"],"Text":['X',"Y"],'Anil':['Movies',"Images"]},loged_in=False,login_show_up=[{"name":"mohit","review":"dash dahs dhas adhads asdhasd hadsahads"},{"name":"Rohit","review":"dash dahs dhas adhads asdhasd hadsahads"}])

@app.route("/home")
def home():
    return render_template("index.html",name=['kiran','mohit','swathi','chotu'],data={"Login":['A',"b","c"],"Text":['X',"Y"],'Anil':['Movies',"Images"]},loged_in=True)





api = Api(app) 

class Hello(Resource): 
  
    # corresponds to the GET request. 
    # this function is called whenever there 
    # is a GET request for this resource 
    def get(self): 
        html_content = '<div>This Is Book</div>'
        return Response(html_content, content_type='text/html')
  
    # Corresponds to POST request 
    def post(self): 
          
        data = request.get_json()     # status code 
        return jsonify({'data': data}), 201

# class validation(Resource):
#        # Corresponds to POST request 
#     def post(self): 
#         data = self.request.get_json()     # status code 
#         print(data)
#         return Response(data, content_type='text/html')
api.add_resource(Hello, '/api/') 
# api.add_resource(validation, '/api/validate-username/') 
app.run(debug=True)