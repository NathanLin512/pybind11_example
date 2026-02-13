#include <pybind11/pybind11.h>
#include <string>

namespace py = pybind11;

class Pet {
public:
    Pet(const std::string &name, int age) : name(name), age(age) { }

    void set_name(const std::string &name_) { name = name_; }
    const std::string &get_name() const { return name; }

    void set_age(int age_) { age = age_; }
    int get_age() const { return age; }

    std::string say_hello() const {
        return "Woof! My name is " + name + " and I am " + std::to_string(age) + " years old.";
    }

private:
    std::string name;
    int age;
};

PYBIND11_MODULE(_example2, m) { // Changed to _example2 for the new module
    m.doc() = "pybind11 example plugin for classes (Example 2)";

    py::class_<Pet>(m, "Pet")
        .def(py::init<const std::string &, int>(), "A Pet class constructor")
        .def("set_name", &Pet::set_name, "Set the pet's name")
        .def("get_name", &Pet::get_name, "Get the pet's name")
        .def("set_age", &Pet::set_age, "Set the pet's age")
        .def("get_age", &Pet::get_age, "Get the pet's age")
        .def("say_hello", &Pet::say_hello, "Make the pet say hello")
        .def_property("name", &Pet::get_name, &Pet::set_name, "The pet's name (read-write property)")
        .def_property_readonly("age_readonly", &Pet::get_age, "The pet's age (read-only property)");
}
