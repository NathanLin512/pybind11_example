import sys
import os

# Add the build directory to the Python path
# This is a temporary solution for testing.
# In a real project, you might install the package properly or set PYTHONPATH.
build_dir = os.path.join(os.path.dirname(__file__), '..', 'build')
sys.path.insert(0, os.path.abspath(build_dir))

try:
    import _example1 # Module for the add function
    print("Module _example1 loaded successfully.")

    result = _example1.add(1, 2) # Call add from _example1
    print(f"1 + 2 = {result}")

    assert result == 3

    print("Test passed!")

except ImportError as e:
    print(f"Error importing _example module: {e}")
    print("Please ensure the C++ module is built and the build directory is in PYTHONPATH.")
    print(f"Current sys.path: {sys.path}")
except Exception as e:
    print(f"An error occurred: {e}")

