cmake_minimum_required(VERSION 3.10)

# Define the project name
project(MyWebServer)

# Set the C++ standard to C++17
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Include header files from the 'lib' directory
include_directories(${CMAKE_SOURCE_DIR}/lib)

# Add the main executable and its source files
add_executable(MyWebServer ${CMAKE_SOURCE_DIR}/src/main.cpp)

# Add platform-specific linker flags and definitions
if(WIN32)
    # Define target Windows version for CreateFile2 and link Winsock for MinGW
    target_compile_definitions(MyWebServer PRIVATE _WIN32_WINNT=0x0602)
    target_link_libraries(MyWebServer ws2_32)
elseif(UNIX)
    target_link_libraries(MyWebServer pthread)
endif()
