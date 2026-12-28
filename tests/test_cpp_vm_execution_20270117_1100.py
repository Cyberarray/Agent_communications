import subprocess
import os

def test_vm_execution():
    # Compile the C++ VM
    # Assuming the structure allows compilation from the root
    # Or just run the existing test.sh in langs/flux/runtime/cpp/
    result = subprocess.run(["bash", "langs/flux/runtime/cpp/test.sh"], capture_output=True, text=True)
    assert result.returncode == 0, f"VM test failed: {result.stderr}"
    print("VM test passed.")

if __name__ == "__main__":
    test_vm_execution()
