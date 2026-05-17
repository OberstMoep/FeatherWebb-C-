#include <httplib.h>
#include <iostream>
#include <algorithm>

// A native C++ function to prove our logic is running in the backend
std::string process_data_in_cpp(const std::string& input) {
    std::string result = input;
    std::reverse(result.begin(), result.end());
    return result;
}

int main() {
    // Create a server instance
    httplib::Server svr;

    // Mount the 'web' directory to serve static files (HTML, CSS, JS).
    // Multiple relative paths are checked to accommodate different execution environments.
    bool mounted = svr.set_mount_point("/", "./web") ||
                   svr.set_mount_point("/", "../web") ||
                   svr.set_mount_point("/", "../../web") ||
                   svr.set_mount_point("/", "../../../web");
    if (!mounted) {
        std::cerr << "Warning: Could not find the 'web' directory. Web UI will not be served." << std::endl;
    }

    // Define an API POST route to handle the button click from the frontend.
    svr.Post("/api/button-click", [](const httplib::Request& req, httplib::Response& res) {
        // Extract 'name' from the URL-encoded form data (automatically parsed by cpp-httplib).
        std::string user_name = "Guest";
        if (req.has_param("name")) {
            user_name = req.get_param_value("name");
        }
        
        std::cout << "Action triggered by: " << user_name << std::endl;

        std::string reversed_name = process_data_in_cpp(user_name);
        std::string msg = "Hello " + user_name + "! Your name reversed by native C++ is: " + reversed_name;

        // Construct JSON using C++ Raw String Literals for perfect readability
        std::string json_response = R"({"status": "success", "message": ")" + msg + R"("})";
        res.set_content(json_response, "application/json");
    });

    std::cout << "Starting server on http://localhost:8080..." << std::endl;
    svr.listen("localhost", 8080);
    
    return 0;
}