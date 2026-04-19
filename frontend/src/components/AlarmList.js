import React from "react";

function AlarmList({ alarms }) {
  return (
    <div>
      <h3>Listado de Alarmas</h3>
      <table border="1">
        <thead>
          <tr>
            <th>ID</th><th>Timestamp</th><th>Tag</th><th>Severity</th><th>Status</th>
          </tr>
        </thead>
        <tbody>
          {alarms.map((alarm) => (
            <tr key={alarm.id}>
              <td>{alarm.id}</td>
              <td>{alarm.timestamp}</td>
              <td>{alarm.tag}</td>
              <td>{alarm.severity}</td>
              <td>{alarm.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default AlarmList;
