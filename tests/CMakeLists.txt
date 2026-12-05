cmake_minimum_required(VERSION 3.15)
project(UnitsTests LANGUAGES CXX)

enable_testing()
add_executable(direct_test direct_test.cpp)
target_include_directories(direct_test PRIVATE ../src)
set_target_properties(direct_test PROPERTIES
    CXX_STANDARD 11 CXX_STANDARD_REQUIRED YES CXX_EXTENSIONS NO)
add_test(NAME direct_test COMMAND direct_test)
