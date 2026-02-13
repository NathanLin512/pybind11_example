cmake_minimum_required(VERSION 3.15...3.27)
project(example_project LANGUAGES CXX)



# Find Python
find_package(Python 3 COMPONENTS Interpreter Development REQUIRED)

# Find pybind11
find_package(pybind11 CONFIG REQUIRED)

# Add our C++ module
# _example is the name of the module when imported in Python (e.g., import _example)
# src/example.cpp specifies the C++ source file location
pybind11_add_module(_example1 src/example1.cpp)

# Add our second C++ module (_example2)
pybind11_add_module(_example2 src/example2.cpp)

# (Optional) Install the module
# These commands are for installing the compiled module into Python's site-packages directory.
# For local testing, you can leave them commented out for now.
# install(TARGETS _example DESTINATION ${PYTHON_SITE_PACKAGES_OR_PREFIX})
