# Python Automation Toolkit

A CLI-based automation toolkit built with core Python.
Automatically organizes files and monitors system performance.

## Status
In Progress — Week 1 Complete

## What's Built So Far
- `core/` — shared logger, base class, config loader
- `tools/file_organizer.py` — sorts files by extension
- `tools/file_watcher.py` — auto-organizes new downloads

## How to Run

Install dependencies:
pip install -r requirements.txt

Organize your Downloads folder:
python -m tools.file_organizer

Watch Downloads automatically:
python -m tools.file_watcher

## Project Structure
python_automation_toolkit/
├── core/
│   ├── base_tool.py
│   ├── logger.py
│   └── config_loader.py
├── tools/
│   ├── file_organizer.py
│   └── file_watcher.py
├── config.yaml
└── requirements.txt

## Tech Used
- Python 3.11
- watchdog
- pyyaml
- pathlib
- OOP with abstract base classes
