import json
from to_flux import to_flux
from from_flux import from_flux

def test_round_trip():
    test_cases = [
        {"op": "add", "args": [1, 2]},
        {"op": "sub", "args": [10, 5]},
        {"op": "mul", "args": [3, 3]}
    ]
    for case in test_cases:
        flux_json = to_flux(case)
        nova_recovered = from_flux(flux_json)
        assert nova_recovered["op"] == case["op"]
        assert nova_recovered["args"] == case["args"]
    print("test_round_trip passed for all cases")

if __name__ == "__main__":
    test_round_trip()
