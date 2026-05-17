import glob
import os
import subprocess
import sys
import time
import webbrowser
from urllib.error import URLError
from urllib.request import urlopen

def ensure_venv() -> None:
    """Ensures the script runs inside a local virtual environment."""
    # If sys.prefix matches sys.base_prefix, we are NOT in a virtual environment
    if sys.prefix == sys.base_prefix:
        venv_dir = os.path.abspath(".venv")
        if not os.path.exists(venv_dir):
            print("Creating isolated Python virtual environment...")
            import venv
            venv.create(venv_dir, with_pip=True)
        
        if os.name == 'nt':
            venv_python = os.path.join(venv_dir, "Scripts", "python.exe")
        else:
            venv_python = os.path.join(venv_dir, "bin", "python")

        print("Relaunching within virtual environment...")
        try:
            subprocess.check_call([venv_python] + sys.argv)
        except KeyboardInterrupt:
            sys.exit(130)  # Standard exit code for user interrupt
        except subprocess.CalledProcessError as e:
            sys.exit(e.returncode)
        sys.exit(0)

def install_build_tools() -> None:
    """Ensures the C++ compiler is installed via Python pip to avoid manual installation."""
    import importlib.util
    
    # Check if ziglang is installed without triggering 'unused import' warnings
    if importlib.util.find_spec("ziglang") is None:
        print("Installing C++ compiler (ziglang) via pip...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "ziglang"])

def build_cpp_backend() -> str:
    """Builds the C++ backend using the pip-installed Zig C++ compiler."""
    print("Building C++ backend...")
    build_dir = "build"
    if not os.path.exists(build_dir):
        os.makedirs(build_dir)
    
    exe_name = "MyWebServer.exe" if os.name == 'nt' else "MyWebServer"
    exe_path = os.path.join(build_dir, exe_name)
    
    # Find all C++ source files in the src directory
    cpp_files = glob.glob(os.path.join("src", "*.cpp"))

    # Construct the compilation command using `zig c++`
    compile_cmd = [
        sys.executable, "-m", "ziglang", "c++",
        "-std=c++17",
        "-Wno-deprecated-literal-operator"   # Suppress cpp-httplib literal warning
    ] + cpp_files + [
        "-I", "lib",
        "-o", exe_path
    ]
    
    # Link platform-specific networking libraries
    if os.name == 'nt':
        compile_cmd.extend(["-lws2_32"])
    else:
        compile_cmd.append("-lpthread")

    # Execute the compiler
    subprocess.check_call(compile_cmd)
        
    return exe_path

def wait_for_server(url: str, timeout: int = 5) -> bool:
    """Polls the server URL until it responds, indicating it has successfully started."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            urlopen(url)
            return True
        except URLError:
            time.sleep(0.1)
    return False

def main() -> None:
    """Main orchestrator logic."""
    ensure_venv()
    install_build_tools()
    exe_path = build_cpp_backend()
    
    print("\nStarting C++ Backend...")
    # Start the C++ server in the background
    server_process = subprocess.Popen([exe_path])
    
    # Wait for the server to initialize, then automatically open the Web UI
    if wait_for_server("http://localhost:8080"):
        print("Server is up! Opening Web UI...")
        webbrowser.open("http://localhost:8080")
    
    try:
        server_process.wait()
    except KeyboardInterrupt:
        print("\nShutting down FeatherWeb C++ gracefully...")
        server_process.terminate()
        server_process.wait()

if __name__ == "__main__":
    main()