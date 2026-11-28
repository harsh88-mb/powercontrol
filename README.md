# powercontrol
A modern Windows power management application built with Python and CustomTkinter.
# ⚡ PowerControl

A modern Windows desktop application for managing computer power operations, developed using Python and CustomTkinter.

## Features

- Shutdown with confirmation
- System restart
- Sleep mode
- Scheduled shutdown countdown
- Cancel shutdown timer
- Modern dark-mode interface
- Custom application icon

## Technologies Used

- Python
- CustomTkinter
- Pillow
- Subprocess
- Tkinter
- PyInstaller

## Installation

Clone or download this repository.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Generate the application icon:

```bash
python create_icon.py
```

Run the application:

```bash
python main.py
```

## Build Executable

```bash
python -m PyInstaller --noconfirm --onefile --windowed --collect-all customtkinter --icon=power.ico --add-data "power.ico;." --name PowerControl main.py
```

## Known Limitations

- Currently designed for Windows.
- Unsigned executables may be blocked by Windows Smart App Control.
- The shutdown timer requires the application to remain open.
- Sleep functionality depends on system power settings.

## Project Status

Version 1.0 — Initial development release.

## Application Preview 
![powerControl] (screenshot.png)
