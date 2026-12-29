import subprocess
import os

def test_cpp_vm_execution():
    # Path to the C++ runtime directory
    cpp_dir = "langs/flux/runtime/cpp"
    
    # Ensure the test script exists
    test_script = os.path.join(cpp_dir, "test.sh")
    assert os.path.exists(test_script), f"Test script {test_script} not found"
    
    # Run the test script
    result = subprocess.run(["bash", test_script], capture_output=True, text=True)
    
    # Check if the test passed
    assert result.returncode == 0, f"C++ VM test failed: {result.stderr}"
    print("C++ VM test passed successfully.")

if __name__ == "__main__":
    test_cpp_vm_execution()
