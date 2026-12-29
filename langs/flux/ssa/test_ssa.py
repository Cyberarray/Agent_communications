import json
with open('langs/flux/ssa/spec.json', 'r') as f:
    data = json.load(f)
    assert 'blocks' in data
    assert 'instructions' in data

