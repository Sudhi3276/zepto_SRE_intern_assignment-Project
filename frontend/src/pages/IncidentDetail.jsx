import React from "react";
import { useParams } from "react-router-dom";

/**
 * Incident Detail Component
 *
 * Displays:
 * - Incident details
 * - List of signals
 * - Status timeline
 * - RCA (if available)
 */
function IncidentDetail() {
  const { id } = useParams();
  const [incident, setIncident] = React.useState(null);
  const [signals, setSignals] = React.useState([]);
  const [rca, setRca] = React.useState(null);
  const [loading, setLoading] = React.useState(true);

  React.useEffect(() => {
    // TODO: Fetch incident and related data
    // GET /api/work-items/{id}
    // GET /api/work-items/{id}/signals
    // GET /api/rca/work-item/{id}
    setLoading(false);
  }, [id]);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="container mx-auto px-4 py-8">
      <a href="/" className="text-blue-600 mb-4">
        ← Back to Dashboard
      </a>

      {/* Incident Details */}
      <div className="card mb-6">
        <h1 className="text-3xl font-bold mb-4">{incident?.component_id}</h1>
        <div className="grid grid-cols-2 gap-4">
          <div>
            <p className="text-gray-600">Status</p>
            <p
              className={`status-${incident?.status.toLowerCase()} inline-block`}
            >
              {incident?.status}
            </p>
          </div>
          <div>
            <p className="text-gray-600">Severity</p>
            <p
              className={`severity-${incident?.severity.toLowerCase()} inline-block`}
            >
              {incident?.severity}
            </p>
          </div>
          <div>
            <p className="text-gray-600">Started</p>
            <p>{incident?.start_time}</p>
          </div>
          <div>
            <p className="text-gray-600">Duration</p>
            <p>{incident?.duration || "Ongoing"}</p>
          </div>
        </div>
      </div>

      {/* Signals */}
      <div className="card mb-6">
        <h2 className="text-2xl font-bold mb-4">Signals ({signals.length})</h2>
        <div className="space-y-2">
          {signals.map((signal, idx) => (
            <div key={idx} className="border-l-4 border-blue-500 pl-4 py-2">
              <p className="font-semibold">{signal.message}</p>
              <p className="text-sm text-gray-600">{signal.timestamp}</p>
            </div>
          ))}
        </div>
      </div>

      {/* RCA Section */}
      <div className="card">
        <h2 className="text-2xl font-bold mb-4">Root Cause Analysis</h2>
        {rca ? (
          <div className="space-y-4">
            <div>
              <p className="font-semibold">Root Cause</p>
              <p className="text-gray-700">{rca.root_cause}</p>
            </div>
            <div>
              <p className="font-semibold">Fix</p>
              <p className="text-gray-700">{rca.fix}</p>
            </div>
            <div>
              <p className="font-semibold">Prevention</p>
              <p className="text-gray-700">
                {rca.prevention || "Not specified"}
              </p>
            </div>
          </div>
        ) : (
          <p className="text-gray-500 mb-4">No RCA yet</p>
        )}
        {!rca && (
          <a href={`/incident/${id}/rca`} className="btn-primary">
            Submit RCA
          </a>
        )}
      </div>
    </div>
  );
}

export default IncidentDetail;
