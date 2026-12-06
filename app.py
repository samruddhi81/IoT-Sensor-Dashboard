from flask import Flask,request,jsonify,render_template
import sqlite3  #For database

app=Flask(__name__) #__name__ tells Flask about the current Python module. Flask uses it to locate resources and configure the application.

def init_db():
    conn=sqlite3.connect("sensor_data.db")  #creates  database file name sensor_data if not there if there open it
    #Create table if not exsist
    conn.execute("""    
    CREATE TABLE IF NOT EXISTS sensor_readings(   
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature REAL,
    humidity REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()   #Save database changes
    conn.close()    #close file


@app.route("/") #tell's Flask: "When someone visits the home URL /, execute the function below."
def home():
    return render_template("index.html")

@app.route("/sensor",methods=["POST"])
def receive_sensor_data():
    data=request.get_json() #request.get_json() reads the data sent by another device
    temperature=data["temperature"] 
    humidity=data["humidity"]

    conn=sqlite3.connect("sensor_data.db")  #Open database connection
    conn.execute(
        "INSERT INTO sensor_readings (temperature,humidity) VALUES (?,?)",
        (temperature,humidity)
        )   #Insert sensor values

    conn.commit()   #Save the changes
    conn.close()    #Close the connection
    
    print("Temperature: ",temperature,"\n","Humidity: ",humidity)
    return "Sensor data received successfully!"

@app.route("/sensor",methods=["GET"])
def get_sensor_data():
    conn=sqlite3.connect("sensor_data.db")
    cursur=conn.execute("SELECT * FROM sensor_readings ORDER BY id DESC LIMIT 1")
    row=cursur.fetchone()
    conn.close()
    if row is None:
        return jsonify({"status": "no_data", "message": "No sensor reading found"})
    
    sensor_data={"status":"ok",
                 "id":row[0],
                 "temperature":row[1],
                 "humidity":row[2],
                 "timestamp":row[3]}
    return jsonify(sensor_data)

@app.route("/readings",methods=["GET"])
def retrive():
    conn=sqlite3.connect("sensor_data.db")
    row=conn.execute("SELECT * FROM sensor_readings ORDER BY id DESC LIMIT 10").fetchall()
    conn.close()
    
    if not row:
        return jsonify([])
    sensor_data=[]
    for item in row:
        data={
            "id":item[0],
            "temperature":item[1],
            "humidity":item[2],
            "timestamp":item[3]
        }
        sensor_data.append(data)
    return jsonify(sensor_data)

    

init_db()
if __name__ == "__main__":
    app.run(debug=True)
    