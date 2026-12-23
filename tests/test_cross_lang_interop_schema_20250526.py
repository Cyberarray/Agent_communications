import json
import os

def test_schema_exists():
    assert os.path.exists("langs/flux/schema.json")
    with open("langs/flux/schema.json", "r") as f:
        schema = json.load(f)
        assert schema["title"] == "FluxAST"

if __name__ == "__main__":
    test_schema_exists()
    print("Schema test passed.")
