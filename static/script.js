let previousReadings = null;
function updateSensorData(sensor){
    const temperatureElement=document.getElementById("temp-value");
    temperatureElement.textContent=sensor.temperature+" °C.";
    const humidityElement=document.getElementById("humidity-value");
    humidityElement.textContent=sensor.humidity+"%";
    const readingTime = document.getElementById("last-updated");
    const date = new Date(sensor.timestamp.replace(" ", "T"));

const tempalert=document.getElementById("temperature-alert");
if (sensor.temperature >= 40){
    tempalert.textContent = "High Temperature Warning";
    tempalert.classList.add("warning");
    tempalert.classList.remove("normal");
}else{
    tempalert.textContent = "Temperature Normal"
    tempalert.classList.add("normal");
    tempalert.classList.remove("warning");
}

const humialert=document.getElementById("humidity-alert");
if (sensor.humidity > 60){
    humialert.textContent = "High Humidity";
    humialert.classList.add("warning");
    humialert.classList.remove("normal");
    humialert.classList.remove("low");
}else if(sensor.humidity >= 30 && sensor.humidity <= 60){
    humialert.textContent = "Normal Humidity";
    humialert.classList.remove("warning");
    humialert.classList.add("normal");
    humialert.classList.remove("low");
}else{
    humialert.textContent = "Low Humidity";
    humialert.classList.remove("warning");
    humialert.classList.remove("normal");
    humialert.classList.add("low");
}


readingTime.textContent = "Last Updated: " + date.toLocaleString();
}
async function loadSensorData(){
    const status=document.getElementById("sensor-status");
    try{
        const response= await fetch("/sensor");
        if (!response.ok) {
            throw new Error("Sensor API request failed");
        }
        const data = await response.json();
        if (data.status == "no_data"){
            status.textContent="No Data"
            status.classList.remove("online");
            status.classList.remove("offline");
        }else{
            status.textContent="Online" ;
            status.classList.add("online");
            status.classList.remove("offline");
            updateSensorData(data);
        }

    }catch(error){
        status.textContent="Offline" ;
        status.classList.add("offline");
        status.classList.remove("online");
    }

}


async function loadReadings() {
    const tableBody = document.getElementById("readings-table");

    try {
        const responses = await fetch("/readings");

        if (!responses.ok) {
            throw new Error("Sensor API request failed");
        }

        const mdata = await responses.json();
        const currentReadings = JSON.stringify(mdata);

        // Skip updating the table if the data has not changed
        if (currentReadings === previousReadings) {
            return;
        }

        // Remember the latest readings
        previousReadings = currentReadings;

        // Clear the table only when data changes
        tableBody.innerHTML = "";

        if (mdata.length === 0) {
            const tableRow = document.createElement("tr");
            const messageCell = document.createElement("td");

            messageCell.textContent = "No sensor readings available.";
            messageCell.colSpan = 4;

            tableRow.appendChild(messageCell);
            tableBody.appendChild(tableRow);
        } else {
            mdata.forEach(function (reading) {
                const tableRow = document.createElement("tr");

                const idCell = document.createElement("td");
                idCell.textContent = reading.id;

                const temperatureCell = document.createElement("td");
                temperatureCell.textContent = reading.temperature;

                const humidityCell = document.createElement("td");
                humidityCell.textContent = reading.humidity;

                const timestampCell = document.createElement("td");
                timestampCell.textContent = reading.timestamp;

                tableRow.appendChild(idCell);
                tableRow.appendChild(temperatureCell);
                tableRow.appendChild(humidityCell);
                tableRow.appendChild(timestampCell);

                tableBody.appendChild(tableRow);
            });
        }

    } catch (error) {
        // Allow the next successful request to rebuild the table
        previousReadings = null;

        tableBody.innerHTML = "";

        const tableRow = document.createElement("tr");
        const tableCell = document.createElement("td");

        tableCell.textContent = "Unable to load sensor readings.";
        tableCell.colSpan = 4;

        tableRow.appendChild(tableCell);
        tableBody.appendChild(tableRow);
    }
}

loadSensorData();
loadReadings();
setInterval(loadSensorData,5000);
setInterval(loadReadings, 5000);