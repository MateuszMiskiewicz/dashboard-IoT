import React, { useEffect, useState } from "react";
import { Line } from "react-chartjs-2";
import Chart from "chart.js/auto";

function App() {
  const [data, setData] = useState([]);
  const [from, setFrom] = useState("");

  useEffect(() => {
    let url = "http://localhost:8000/items";

    if (from) {
      url += `?from_date=${from}`;
    }

    fetch(url)
      .then(res => res.json())
      .then(data => setData(data))
      .catch(err => console.log(err));
  }, [from]);

  const chartData = {
    labels: data.map(d => d.timestamp),
    datasets: [
      {
        label: "Temperature",
        data: data.map(d => d.temperature),
      },
      {
        label: "Humidity",
        data: data.map(d => d.humidity),
      }
    ]
  };

  return (
    <div style={{ width: "800px", margin: "auto" }}>
      <h1>IoT Dashboard</h1>

      <input
        type="datetime-local"
        onChange={e => setFrom(e.target.value)}
      />

      <Line data={chartData} />
    </div>
  );
}

export default App;