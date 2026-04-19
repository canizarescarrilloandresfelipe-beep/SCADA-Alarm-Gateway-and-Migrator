import React, { useState, useEffect } from "react";
import { getAlarms, getTopTags } from "./api";
import AlarmList from "./components/AlarmList";
import Filters from "./components/Filters";
import TopTagsChart from "./components/TopTagsChart";

function App() {
  const [alarms, setAlarms] = useState([]);
  const [filters, setFilters] = useState({ tag: "", severity: "", from_time: "", to_time: "" });
  const [topTags, setTopTags] = useState([]);

  useEffect(() => {
    getAlarms(filters).then((res) => setAlarms(res.data));
    getTopTags().then((res) => setTopTags(res.data));
  }, [filters]);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Gestión de Alarmas Industriales</h1>
      <Filters filters={filters} setFilters={setFilters} />
      <AlarmList alarms={alarms} />
      <TopTagsChart data={topTags} />
    </div>
  );
}

export default App;
