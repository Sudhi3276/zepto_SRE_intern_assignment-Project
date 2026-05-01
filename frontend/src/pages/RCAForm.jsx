import React from "react";
import { useParams, useNavigate } from "react-router-dom";

/**
 * RCA Form Component
 *
 * Form for submitting Root Cause Analysis:
 * - Root cause
 * - Fix
 * - Prevention measures (optional)
 */
function RCAForm() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [formData, setFormData] = React.useState({
    root_cause: "",
    fix: "",
    prevention: "",
  });
  const [errors, setErrors] = React.useState({});
  const [loading, setLoading] = React.useState(false);

  const validateForm = () => {
    const newErrors = {};

    if (!formData.root_cause.trim() || formData.root_cause.length < 10) {
      newErrors.root_cause = "Root cause must be at least 10 characters";
    }

    if (!formData.fix.trim() || formData.fix.length < 10) {
      newErrors.fix = "Fix must be at least 10 characters";
    }

    return newErrors;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    const newErrors = validateForm();
    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    setLoading(true);
    try {
      // TODO: Submit RCA to API
      // POST /api/rca
      // {
      //   work_item_id: id,
      //   root_cause: formData.root_cause,
      //   fix: formData.fix,
      //   prevention: formData.prevention,
      // }

      navigate(`/incident/${id}`);
    } catch (error) {
      console.error("Error submitting RCA:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mx-auto px-4 py-8">
      <a href={`/incident/${id}`} className="text-blue-600 mb-4">
        ← Back to Incident
      </a>

      <div className="card max-w-2xl">
        <h1 className="text-3xl font-bold mb-6">Submit Root Cause Analysis</h1>

        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Root Cause */}
          <div>
            <label className="block font-semibold mb-2">Root Cause *</label>
            <textarea
              className={`w-full px-4 py-2 border rounded ${
                errors.root_cause ? "border-red-500" : "border-gray-300"
              }`}
              rows="4"
              placeholder="Describe the root cause of the incident..."
              value={formData.root_cause}
              onChange={(e) =>
                setFormData({ ...formData, root_cause: e.target.value })
              }
            />
            {errors.root_cause && (
              <p className="text-red-500 text-sm mt-1">{errors.root_cause}</p>
            )}
          </div>

          {/* Fix */}
          <div>
            <label className="block font-semibold mb-2">Fix *</label>
            <textarea
              className={`w-full px-4 py-2 border rounded ${
                errors.fix ? "border-red-500" : "border-gray-300"
              }`}
              rows="4"
              placeholder="Describe the fix that was applied..."
              value={formData.fix}
              onChange={(e) =>
                setFormData({ ...formData, fix: e.target.value })
              }
            />
            {errors.fix && (
              <p className="text-red-500 text-sm mt-1">{errors.fix}</p>
            )}
          </div>

          {/* Prevention */}
          <div>
            <label className="block font-semibold mb-2">
              Prevention Measures (Optional)
            </label>
            <textarea
              className="w-full px-4 py-2 border border-gray-300 rounded"
              rows="4"
              placeholder="What measures will prevent this incident in the future?..."
              value={formData.prevention}
              onChange={(e) =>
                setFormData({ ...formData, prevention: e.target.value })
              }
            />
          </div>

          {/* Buttons */}
          <div className="flex gap-4">
            <button
              type="submit"
              disabled={loading}
              className="btn-primary disabled:opacity-50"
            >
              {loading ? "Submitting..." : "Submit RCA"}
            </button>
            <button
              type="button"
              onClick={() => navigate(`/incident/${id}`)}
              className="btn-secondary"
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default RCAForm;
