import React from "react";
import { Bar } from "react-chartjs-2";

function TopTagsChart({ data }) {
  const chartData = {
    labels: data.map((item) => item.tag),
    datasets: [
      {
        label: "Eventos por Tag",
        data: data.map((item) => item.total),
        backgroundColor: "rgba(75,192,192,0.6)"
      }
    ]
  };

  return (
    <div>
      <h3>Top Tags</h3>
      <Bar data={chartData} />
    </div>
  );
}

export default TopTagsChart;
