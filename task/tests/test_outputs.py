import json
from pathlib import Path

def test_output_exists():
    """The agent must write /app/output.json."""
    output_path = Path("/app/output.json")
    assert output_path.exists(), f"Output file {output_path} does not exist."

def test_output_schema():
    """output.json contains the required success status and accuracy score."""
    output_path = Path("/app/output.json")
    try:
        data = json.loads(output_path.read_text())
    except Exception as e:
        assert False, f"Failed to parse output.json as JSON: {e}"

    assert "status" in data, "Missing 'status' key in output.json"
    assert data["status"] == "success", f"Expected status 'success', got {data.get('status')}"
    
    assert "accuracy" in data, "Missing 'accuracy' key in output.json"
    assert isinstance(data["accuracy"], (int, float)), "'accuracy' must be a numeric value"
    assert 0.0 <= data["accuracy"] <= 1.0, f"Accuracy {data['accuracy']} is out of valid range [0.0, 1.0]"