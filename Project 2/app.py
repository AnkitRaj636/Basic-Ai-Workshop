from flask import Flask , render_template , request , url_for
import numpy as np
app = Flask(__name__)  #magic keyword
import joblib
model = joblib.load("modell.knn")
app = Flask(__name__)
@app.route('/')
def home():
    return render_template("index.html")

@app.route("/" , methods = ['POST','GET'])
def predict():
      if request.method =="POST":
          travel= int(request.form["travel_type"])
          cls = int(request.form['travel_class'])
          satisfaction = int(request.form['satisfaction'])
          flightdistance = int(request.form['flight_distance'])
          lst =[[travel,cls,satisfaction,flightdistance]]
          print("fhvbdgvfg",lst)

      pred = model.predict(lst)
      pred_value = float(pred[0])     # extract first value
      print("output", int(pred_value))

      return render_template("/index.html", prediction =int(pred_value))


if __name__ =="__main__":
    app.run(debug = True)