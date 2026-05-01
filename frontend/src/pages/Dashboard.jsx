import React from "react";

/**
 * Dashboard Component
 *
 * Displays:
 * - Live incidents sorted by severity
 * - Filters for status and severity
 * - Metrics/KPIs
 */
function Dashboard() {
  const [incidents, setIncidents] = React.useState([]);
  const [loading, setLoading] = React.useState(true);
  const [filters, setFilters] = React.useState({ status: "", severity: "" });

  React.useEffect(() => {
    // TODO: Fetch incidents from API
    // GET /api/work-items?status=...&severity=...
    setLoading(false);
  }, [filters]);

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-4xl font-bold mb-8">Incident Management Dashboard</h1>

      {/* Filters */}
      <div className="card mb-6 flex gap-4">
        <select
          className="px-4 py-2 border rounded"
          onChange={(e) => setFilters({ ...filters, status: e.target.value })}
        >
          <option value="">All Status</option>
          <option value="OPEN">Open</option>
          <option value="INVESTIGATING">Investigating</option>
          <option value="RESOLVED">Resolved</option>
          <option value="CLOSED">Closed</option>
        </select>

        <select
          className="px-4 py-2 border rounded"
          onChange={(e) => setFilters({ ...filters, severity: e.target.value })}
        >
          <option value="">All Severity</option>
          <option value="HIGH">High</option>
          <option value="MEDIUM">Medium</option>
          <option value="LOW">Low</option>
        </select>
      </div>

      {/* Metrics */}
      <div className="grid grid-cols-4 gap-4 mb-8">
        <div className="card text-center">
          <p className="text-gray-600">Active Incidents</p>
          <p className="text-3xl font-bold">5</p>
        </div>
        <div className="card text-center">
          <p className="text-gray-600">Signals/sec</p>
          <p className="text-3xl font-bold">9820</p>
        </div>
        <div className="card text-center">
          <p className="text-gray-600">Avg MTTR</p>
          <p className="text-3xl font-bold">15m</p>
        </div>
        <div className="card text-center">
          <p className="text-gray-600">Queue Lag</p>
          <p className="text-3xl font-bold">120ms</p>
        </div>
      </div>

      {/* Incidents Table */}
      <div className="card">
        <h2 className="text-2xl font-bold mb-4">Live Incidents</h2>
        {loading ? (
          <p>Loading...</p>
        ) : incidents.length === 0 ? (
          <p className="text-gray-500">No incidents found</p>
        ) : (
          <table className="w-full">
            <thead>
              <tr className="border-b">
                <th className="text-left py-3 px-4">ID</th>
                <th className="text-left py-3 px-4">Component</th>
                <th className="text-left py-3 px-4">Status</th>
                <th className="text-left py-3 px-4">Severity</th>
                <th className="text-left py-3 px-4">Started</th>
                <th className="text-left py-3 px-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              {incidents.map((incident) => (
                <tr key={incident.id} className="border-b hover:bg-gray-50">
                  <td className="py-3 px-4">{incident.id}</td>
                  <td className="py-3 px-4">{incident.component_id}</td>
                  <td className="py-3 px-4">
                    <span className={`status-${incident.status.toLowerCase()}`}>
                      {incident.status}
                    </span>
                  </td>
                  <td className="py-3 px-4">
                    <span
                      className={`severity-${incident.severity.toLowerCase()}`}
                    >
                      {incident.severity}
                    </span>
                  </td>
                  <td className="py-3 px-4">{incident.start_time}</td>
                  <td className="py-3 px-4">
                    <a
                      href={`/incident/${incident.id}`}
                      className="text-blue-600"
                    >
                      View
                    </a>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
