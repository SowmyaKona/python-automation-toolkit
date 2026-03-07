# Python Automation Toolkit
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
A CLI-based automation toolkit built with pure Python.
Organizes files automatically, monitors system performance in the background, and generates formatted Excel reports — all from one command line interface.
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Status
Complete — All 4 tools built and working
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Why This Project
- **Downloads folder overflowing?** → File Organizer sorts everything in seconds
- **Tired of manually organizing every download?** → File Watcher does it automatically the moment a file appears
- **Computer running slow but don't know why?** → System Monitor tracks CPU and RAM in background and alerts you when something spikes
- **Want to know your system's performance over time?** → Report Generator turns raw data into a clean Excel report
- Built to demonstrate core Python depth — OOP, threading, event-driven design, and config-driven architecture.
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## How It Works
### Architecture
```
You type a command
    → main.py routes to the right tool
        → Tool class inherits from BaseTool (logger + config automatic)
            → Tool runs its logic
                → Result logged to terminal + log file
```
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
### 4 Layers
- **CLI** → `main.py` — reads your command and routes to the correct tool
- **Tools** → `tools/` — 4 tool classes, each does exactly one job
- **Core** → `core/` — shared logger, abstract base class, config loader
- **Config** → `config.yaml` — all settings live here, zero hardcoded values in code
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## The 4 Tools
### 1. File Organizer
Scans a folder and sorts every file into subfolders based on extension.
- `.pdf`, `.docx`, `.csv` → `Documents/`
- `.jpg`, `.png` → `Images/`
- `.ipynb` → `Jupyter_Notebooks/`
- `.py`, `.js` → `Code/`
```
python main.py organize
```

### 2. File Watcher
Sits in the background and watches your Downloads folder.
The moment a new file appears — it automatically organizes it.
No manual running needed.
```
python main.py watch
```

### 3. System Monitor
Every 10 seconds reads CPU%, RAM%, Disk% using psutil.
Writes each reading to a CSV file with timestamp.
Fires a warning alert if CPU or RAM crosses your threshold.
Runs silently in a background thread.
```
python main.py monitor --interval 10
```

### 4. Report Generator
Reads the CSV that System Monitor has been filling.
Calculates averages, peaks, and minimums.
Generates a formatted Excel file with two sheets — Summary and Raw Data.
```
python main.py report
```
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Project Structure
```
python_automation_toolkit/
├── core/
│   ├── base_tool.py        ← abstract base class, all tools inherit
│   ├── logger.py           ← shared rotating file logger
│   └── config_loader.py    ← reads config.yaml
├── tools/
│   ├── file_organizer.py   ← sorts files by extension
│   ├── file_watcher.py     ← event-driven auto organizer
│   ├── system_monitor.py   ← threading + CSV logging + alerts
│   └── report_generator.py ← CSV → formatted Excel
├── main.py                 ← CLI entry point
├── config.yaml             ← all settings live here
└── requirements.txt
```
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Key Python Concepts Used
- **OOP + Inheritance** — `BaseTool` is the base class. All 4 tools inherit logger, config, and error handling automatically
- **Abstract Base Class** — `BaseTool(ABC)` forces every tool to implement `run()` or Python throws an error
- **Threading** — `SystemMonitor` runs its polling loop in a background thread — silent while you work
- **Event-driven design** — `FileWatcher` uses watchdog to detect file system events and fires instantly
- **Decorators** — `@abstractmethod` on `BaseTool.run()` enforces the interface contract
- **File I/O** — `pathlib` for path handling, `shutil` for moving files
- **Config-driven architecture** — zero hardcoded values, everything lives in `config.yaml`
- **CSV handling** — Python's built-in `csv` module reads and writes system stats
- **Excel generation** — `openpyxl` builds formatted reports with headers, colors, and multiple sheets
- **Rotating logs** — `RotatingFileHandler` keeps log files under 1MB automatically
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## How to Run
**Install dependencies:**
```
pip install -r requirements.txt
```

**Organize Downloads folder once:**
```
python main.py organize
```

**Auto-organize every new download:**
```
python main.py watch
```

**Monitor system in background:**
```
python main.py monitor --interval 10
```

**Generate weekly Excel report:**
```
python main.py report
```
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Tech Stack
- Python 3.11
- watchdog — file system event monitoring
- psutil — system performance metrics
- openpyxl — Excel file generation
- pyyaml — YAML config parsing
- pathlib — file path operations
- threading — background execution
- argparse — CLI interface
