# FeatherWeb C++ 🪶

A remarkably lightweight, zero-configuration framework for building cross-platform applications using a **C++ backend** and an **HTML/JS Web UI**. 

Say goodbye to complex C++ build environments! This project uses a Python orchestrator to automatically download a C++ compiler via `pip`, compile your C++ code, launch a local web server, and open your native browser—all with a single command.

## ✨ Features

- **Zero Setup**: No need to manually install a C++ compiler or CMake.
- **Cross-Platform**: Works flawlessly on Windows, macOS, and Linux.
- **No Heavy Dependencies**: Uses header-only libraries (`cpp-httplib`). No Boost, no massive binaries.
- **Bring Your Own Frontend**: Write your UI in vanilla HTML/CSS/JS, or drop in compiled Vue/React apps.
- **Native Feel**: Automatically opens the default browser as your application window.

## 🚀 Quick Start

### Prerequisites
You only need **one** thing installed on your system:
1. **Python 3.x** (That's it!)

### Run the Application
Clone this repository, open your terminal, and run:

```bash
python run.py
```

**That's it!** The Python script will automatically:
1. Download a complete C/C++ compiler (`ziglang`) into your Python environment.
2. Compile the C++ backend.
3. Spin up the web server.
4. Launch your Web UI in your browser.

## 📁 Project Structure

```text
.
├── run.py                 # The magic Python orchestrator
├── src/
│   └── main.cpp           # Your C++ backend logic and API routes
├── web/
│   └── index.html         # Your Web UI (HTML, CSS, JS)
└── lib/
    └── httplib.h          # Header-only C++ web server library
```

## 🧠 How it Works

### The Backend (C++)
The C++ backend utilizes `cpp-httplib` to serve static files from the `/web` directory and listen for API requests. You can define routes to handle data processing, file I/O, or OS-level system calls at native C++ speeds.

### The Frontend (Web UI)
The frontend interacts with the C++ backend using standard asynchronous JavaScript `fetch()` calls. Natively parse form data or JSON back and forth!

### The Orchestrator (Python)
The `run.py` wrapper uses Python's `importlib` and `subprocess` modules to pull CMake from pip directly into the local environment. It abstracts away the traditional pain points of distributing C++ source code.

## 🛠️ Modifying the Project

1. Add your HTML/CSS/JS to the `web/` folder.
2. Add your C++ logic to `src/main.cpp`.
3. Relaunch with `python run.py` to instantly recompile and see your changes!

## 📄 License

MIT License. Free to use and distribute.