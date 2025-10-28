# Project Structure

## Directory Layout

```
image-compressor/
├── src/                    # Source code package
│   ├── __init__.py        # Package initializer
│   ├── gui.py             # GUI components (tkinter)
│   ├── controller.py      # Application controller & orchestration
│   ├── compressor.py      # Compression engine
│   ├── models.py          # Data models (dataclasses)
│   └── utils.py           # Utility functions
├── main.py                # Entry point
├── requirements.txt       # Python dependencies
├── compressor.log         # Runtime log file
└── README.md              # Documentation (Bahasa Indonesia)
```

## Module Responsibilities

### `main.py`

Entry point yang setup logging dan launch GUI.

### `src/gui.py`

- Tkinter-based GUI dengan layout 600x400
- File/folder selection dialogs
- Progress bar dan status updates
- Threading untuk non-blocking compression
- Bahasa Indonesia untuk semua UI text

### `src/controller.py`

- Input validation
- File discovery (scan folders untuk images)
- Orchestrate compression workflow
- Progress callbacks ke GUI
- Error handling dan statistics aggregation
- Cancel functionality

### `src/compressor.py`

- Core compression logic per format (JPEG, PNG, WebP)
- Format-specific optimization (progressive JPEG, PNG level 9, etc.)
- RGBA to RGB conversion untuk JPEG compatibility
- EXIF metadata preservation via piexif

### `src/models.py`

- `CompressionResult`: Single file result
- `CompressionStats`: Batch statistics

### `src/utils.py`

- File size formatting (B, KB, MB, GB)
- Image validation
- Reduction percentage calculation
- Logging setup

## Code Conventions

- **Language**: Bahasa Indonesia untuk comments, docstrings, UI text, dan variable names
- **Docstrings**: Simple format tanpa type hints (types di function signatures)
- **Type hints**: Digunakan di function signatures
- **Logging**: Menggunakan module-level logger via `logging.getLogger(__name__)`
- **Error handling**: Custom `ValidationError` exception untuk user-facing errors
- **Constants**: UPPERCASE di class level (e.g., `SUPPORTED_FORMATS`, `DEFAULT_QUALITY`)
