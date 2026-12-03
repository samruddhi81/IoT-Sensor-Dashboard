from flask import Flask,request
app=Flask(__name__) #__name__ tells Flask about the current Python module. Flask uses it to locate resources and configure the application.
@app.route("/") #tell's Flask: "When someone visits the home URL /, execute the function below."
def home():
    return "IoT Sensor Monitoring Backend is Running!"
@app.route("/sensor",methods=["POST"])
def receive_sensor_data():
    data=request.get_json() #request.get_json() reads the data sent by another device
    temperature=data["temperature"]
    humidity=data["humidity"]
    print("Temperature: ",temperature,"\n","Humidity: ",humidity)
    return "Sensor data received successfully!"
if __name__=="__main__":
    app.run(debug=True)