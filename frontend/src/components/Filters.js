import React from "react";

function Filters({ filters, setFilters }) {
  const handleChange = (e) => {
    setFilters({ ...filters, [e.target.name]: e.target.value });
  };

  return (
    <div>
      <h3>Filtros</h3>
      <input name="tag" placeholder="Tag" onChange={handleChange} />
      <input name="severity" placeholder="Severity (0-5)" onChange={handleChange} />
      <input name="from_time" placeholder="Desde (YYYY-MM-DD)" onChange={handleChange} />
      <input name="to_time" placeholder="Hasta (YYYY-MM-DD)" onChange={handleChange} />
    </div>
  );
}

export default Filters;
