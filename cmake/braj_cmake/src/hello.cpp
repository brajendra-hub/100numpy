#include "braj_header.h"
#include <iostream>
#include <string>


Greeter::Greeter(const std::string& userName) : name(userName) {}

void Greeter::sayHello() const {
    std::cout << "Hello, " << name << "!!\n";
}

addtwoNum::addtwoNum() {}

void addtwoNum:: getsum(int a, int b) {
    std::cout << a+b << std::endl;
}