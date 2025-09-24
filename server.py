import json
import time
from flask import Flask, render_template, jsonify, send_from_directory, request

app = Flask(__name__, template_folder='templates', static_folder='static')

# Route for the main page
@app.route('/')
def index():
    """Serves the main index.html page."""
    return render_template('index.html')

# Route to provide the agent definition as a JSON API
@app.route('/agent_definition.json')
def agent_definition():
    """Serves the agent_definition.json file."""
    return send_from_directory('.', 'agent_definition.json', mimetype='application/json')

# The static files (CSS, JS) are automatically handled by Flask,
# but this explicit route can help in some deployment scenarios.
@app.route('/static/<path:path>')
def send_static(path):
    """Serves static files."""
    return send_from_directory('static', path)

@app.route('/api/execute', methods=['POST'])
def execute_task():
    """
    Simulates running an agent task.
    Accepts a JSON payload with task details and returns a mock response.
    """
    task_data = request.get_json()
    objective = task_data.get('objective', 'No objective provided')

    # Simulate a delay for a more realistic feel
    time.sleep(1.5)

    # Create a mock response based on the output_schema
    timestamp = int(time.time())
    mock_response = {
        "request_id": f"req_{timestamp}",
        "human_summary": (
            f"1) Simulated run for objective: '{objective}'.\n"
            "2) Generated mock forecast and churn prediction tables.\n"
            "3) Produced a Power BI dashboard specification.\n"
            "4) Next steps are ready for review."
        ),
        "result_json": {
            "tables": [
                {"name": "forecast_table", "rows_url": f"/sim/outputs/forecast_{timestamp}.parquet", "row_count": 120},
                {"name": "churn_predictions", "rows_url": f"/sim/outputs/churn_{timestamp}.parquet", "row_count": 500}
            ],
            "models": [
                {"model_id": f"xgb_forecast_{timestamp}", "type": "XGBoostRegressor", "metrics": {"MAPE": 0.12, "RMSE": 45.6}}
            ],
            "dashboards": [
                {"report_name": "Simulated_Analytics_Dashboard", "powerbi_spec_url": f"/sim/outputs/powerbi_spec_{timestamp}.json"}
            ],
            "notebook_url": f"/sim/notebooks/analysis_{timestamp}.ipynb",
            "next_steps": [
                "Review the generated dashboard specification.",
                "Approve model for deployment.",
                "Verify data sources are correct."
            ]
        },
        "status": "success",
        "errors": []
    }

    return jsonify(mock_response)

if __name__ == '__main__':
    # Using host='0.0.0.0' makes the server accessible from outside the container,
    # which is useful for development and testing.
    app.run(host='0.0.0.0', port=8080, debug=True)
