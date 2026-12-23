from flask import Flask , render_template , request , url_for
import numpy as np
app = Flask(__name__)  #magic keyword
import joblib
model = joblib.load("model.lb")
app = Flask(__name__)
@app.route('/')
def home():
    return render_template("index.html")
@app.route("/contact")
def contact():
    return render_template("contact.html")
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/project")
def project():
    return render_template("./project.html")
@app.route("/project" , methods = ['POST','GET'])
def predict():
      if request.method =="POST":
          brand_name = request.form["brand_name"]
          owner = int(request.form['owner'])
          age = int(request.form['age'])
          power = int(request.form['power'])
          kms_driven = int(request.form['kms_driven'])
          dct = {'Honda' : 1, 'TVS' : 2, 'Bajaj' : 3, 'Yamaha' : 4, 'Hero' : 5, 'Royal Enfield' : 6, 'Suzuki' : 7, 'KTM' : 8, 'Mahindra' : 9, 'Ducati' : 10, 'Harley-Davidson' : 11, 'Aprilia' : 12, 'BMW' : 13, 'Benelli' : 14, 'Jawa' : 15 , 'Triumph' : 16, 'Kawasaki' : 17, 'UM' : 18, 'Moto Guzzi' : 19, 'Husqvarna' : 20 }

          brand_name =dct[brand_name]
          lst =[[brand_name,owner,age,power,kms_driven]]
          print("fhvbdgvfg",lst)

      
      pred = model.predict(lst)

      pred_value = float(pred[0])     # extract first value
      print("output", int(pred_value))

      return render_template("/project.html", prediction =int(pred_value))


if __name__ =="__main__":
    app.run(debug = True)