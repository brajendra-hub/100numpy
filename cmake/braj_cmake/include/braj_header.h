#ifndef BRAJ_HEADER_H
#define BRAJ_HEADER_H

#include <string>

class Greeter {
    private:
    std::string name;

    public:
    Greeter(const std::string& userName);
    void sayHello() const;
};

class addtwoNum {
    private:
    int num1, num2;

    public:
    addtwoNum();
    void getsum(int a, int b);
};

#endif