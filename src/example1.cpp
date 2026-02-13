#include <pybind11/pybind11.h>

int add(int i, int j) {
    return i + j;
}

PYBIND11_MODULE(_example1, m) { // Module named _example1 for the add function
    m.doc() = "pybind11 example plugin for adding two numbers";
    m.def("add", &add, "A function which adds two numbers");
}