cmake_minimum_required(VERSION 3.16)
project(cvmath LANGUAGES CXX)

option(CVM_REFERENCE "Test loi giai tham khao thay vi ma nen" OFF)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(POLICY CMP0135)
  cmake_policy(SET CMP0135 NEW)
endif()
include(FetchContent)
# Eigen và Sophus là header-only: chỉ tải mã nguồn, không chạy CMake của chúng.
FetchContent_Declare(eigen
  URL https://gitlab.com/libeigen/eigen/-/archive/3.4.0/eigen-3.4.0.tar.gz
  SOURCE_SUBDIR khong-build)
FetchContent_Declare(sophus
  URL https://github.com/strasdat/Sophus/archive/refs/tags/1.24.6.tar.gz
  SOURCE_SUBDIR khong-build)
FetchContent_Declare(googletest
  URL https://github.com/google/googletest/archive/refs/tags/v1.15.2.tar.gz)
set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(eigen sophus googletest)

add_library(cvmath INTERFACE)
if(CVM_REFERENCE)
  target_include_directories(cvmath INTERFACE reference)
else()
  target_include_directories(cvmath INTERFACE include)
endif()
target_include_directories(cvmath SYSTEM INTERFACE ${eigen_SOURCE_DIR} ${sophus_SOURCE_DIR})
target_compile_definitions(cvmath INTERFACE SOPHUS_USE_BASIC_LOGGING)

enable_testing()
add_executable(test_geometry test_geometry.cpp)
target_link_libraries(test_geometry PRIVATE cvmath GTest::gtest_main)
if(MSVC)
  target_compile_options(test_geometry PRIVATE /utf-8 /W3)
else()
  target_compile_options(test_geometry PRIVATE -Wall -Wextra)
endif()
include(GoogleTest)
gtest_discover_tests(test_geometry)
