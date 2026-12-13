cmake_minimum_required(VERSION 3.16)
project(Braj_CMake LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Defining the executable file hello_world which will hold final output of src files
add_executable(hello_world
    src/main.cpp
    src/hello.cpp
)

# Tell the compiler where to find header files
target_include_directories(hello_world PRIVATE include)