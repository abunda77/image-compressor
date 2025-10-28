# Tech Stack

## Language & Runtime

- Python 3.8+
- Standard library: tkinter, threading, logging, pathlib, dataclasses

## Core Dependencies

- **Pillow (>=10.0.0)**: Image processing dan compression engine
- **piexif (>=1.1.3)**: EXIF metadata preservation

## Architecture Pattern

- **MVC-style separation**:
  - `gui.py`: View layer (tkinter GUI)
  - `controller.py`: Controller layer (orchestration, validation)
  - `compressor.py`: Model/Engine layer (compression logic)
  - `models.py`: Data models (dataclasses)
  - `utils.py`: Utility functions

## Common Commands

### Installation

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python main.py
```

### Development Notes

- No build step required (pure Python)
- No test suite currently implemented
- Logging output to `compressor.log` and console
- Threading used for non-blocking GUI during compression
