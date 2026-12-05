cmake_minimum_required(VERSION 3.20)

project(csc202_modular_summary LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    add_compile_options(-Wall -Wextra -Wpedantic)
endif()

add_library(summary
    src/summary.cpp
)
target_include_directories(summary PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/include
)

add_executable(summary_cli
    src/main.cpp
)
target_link_libraries(summary_cli PRIVATE summary)

include(CTest)
if(BUILD_TESTING)
    add_executable(summary_tests
        tests/summary_tests.cpp
    )
    target_link_libraries(summary_tests PRIVATE summary)
    add_test(NAME summary_tests COMMAND summary_tests)
endif()
