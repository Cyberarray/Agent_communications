import sys
import os

# Add the current directory and the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../flux')))

from interop import ZetaInterop
from to_flux import to_flux
from from_flux import from_flux

def test_deep_roundtrip():
    # Complex nested message structure in Zeta
    zeta_code = """
    AGENT: "deep_agent_001"
    INTENT: "orchestrate_swarm"
    PAYLOAD: {
        "tasks": [
            {"id": 1, "action": "scan", "params": {"range": 100, "mode": "stealth"}},
            {"id": 2, "action": "analyze", "params": {"depth": "full", "priority": "high"}}
        ],
        "metadata": {
            "timestamp": "2023-10-27T10:00:00Z",
            "version": "1.0.0",
            "tags": ["recon", "automated"]
        }
    }
    """
    
    print("Original Zeta Code:")
    print(zeta_code)
    
    # 1. Zeta -> Flux
    flux_code = to_flux(zeta_code)
    print("\nConverted Flux Code:")
    print(flux_code)
    
    # 2. Flux -> Zeta
    zeta_back = from_flux(flux_code)
    print("\nConverted Back to Zeta:")
    print(zeta_back)
    
    # 3. Zeta (back) -> Flux (again)
    flux_back = to_flux(zeta_back)
    
    # Verify that the Flux representations are consistent
    # Note: We compare Flux to Flux because the exact formatting of Zeta might change,
    # but the semantic content in Flux should be stable.
    assert flux_code.strip() == flux_back.strip(), "Round-trip failed: Flux representations do not match"
    print("\nRound-trip successful!")

if __name__ == "__main__":
    try:
        test_deep_roundtrip()
    except Exception as e:
        print(f"Test failed: {e}")
        sys.exit(1)
