# Design Document - Image Compressor

## Overview

Image Compressor adalah aplikasi desktop berbasis Python yang menggunakan Tkinter untuk GUI dan Pillow (PIL) untuk image processing. Aplikasi ini dirancang dengan arsitektur modular yang memisahkan concerns antara UI, business logic, dan image processing untuk maintainability dan testability yang baik.

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────┐
│           GUI Layer (Tkinter)           │
│  - Main Window                          │
│  - File/Folder Selection                │
│  - Progress Display                     │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│      Application Controller Layer       │
│  - Input Validation                     │
│  - Process Orchestration                │
│  - Error Handling                       │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│      Compression Engine Layer           │
│  - Image Loading                        │
│  - Format Detection                     │
│  - Compression Logic                    │
│  - File Writing                         │
└─────────────────────────────────────────┘
```

### Technology Stack

- **Python 3.8+**: Base language
- **Tkinter**: GUI framework (built-in dengan Python)
- **Pillow (PIL)**: Image processing library
- **pathlib**: File path handling
- **threading**: Background processing untuk menjaga UI responsive

## Components and Interfaces

### 1. GUI Component (`gui.py`)

**Responsibility**: Menampilkan antarmuka pengguna dan menangani user interactions

**Key Classes**:

```python
class ImageCompressorGUI:
    """Main GUI window untuk aplikasi"""

    def __init__(self):
        """Initialize main window dan semua widgets"""

    def create_widgets(self):
        """Membuat dan mengatur layout semua UI elements"""

    def select_input_file(self):
        """Handler untuk tombol pilih file"""

    def select_input_folder(self):
        """Handler untuk tombol pilih folder"""

    def select_output_folder(self):
        """Handler untuk tombol pilih output folder"""

    def start_compression(self):
        """Handler untuk tombol compress"""

    def update_progress(self, current: int, total: int, filename: str):
        """Update progress bar dan status label"""

    def show_completion(self, stats: dict):
        """Tampilkan dialog completion dengan statistics"""

    def show_error(self, message: str):
        """Tampilkan error message dialog"""
```

**UI Layout**:

```
┌────────────────────────────────────────────────┐
│         Image Compressor Application           │
├────────────────────────────────────────────────┤
│                                                │
│  Input Source:                                 │
│  ┌──────────────────────────────────────────┐ │
│  │ [Path akan ditampilkan di sini]          │ │
│  └──────────────────────────────────────────┘ │
│  [Pilih File]  [Pilih Folder]                 │
│                                                │
│  Output Folder:                                │
│  ┌──────────────────────────────────────────┐ │
│  │ [Path output akan ditampilkan di sini]   │ │
│  └──────────────────────────────────────────┘ │
│  [Pilih Folder Output]                        │
│                                                │
│  ┌──────────────────────────────────────────┐ │
│  │ Progress: ████████░░░░░░░░░░░░ 40%       │ │
│  └──────────────────────────────────────────┘ │
│  Status: Memproses image_001.jpg...           │
│                                                │
│              [Mulai Kompresi]                  │
│                                                │
└────────────────────────────────────────────────┘
```

### 2. Application Controller (`controller.py`)

**Responsibility**: Mengkoordinasikan antara GUI dan Compression Engine

**Key Classes**:

```python
class CompressionController:
    """Controller untuk orchestrate compression process"""

    def __init__(self, gui_callback):
        """Initialize dengan callback ke GUI untuk updates"""

    def validate_input(self, input_path: str) -> tuple[bool, str]:
        """Validasi input path dan return (is_valid, error_message)"""

    def get_image_files(self, path: str) -> list[Path]:
        """Scan dan return list semua image files dari path"""

    def compress_images(self, input_path: str, output_folder: str):
        """Main method untuk start compression process"""

    def _process_single_image(self, image_path: Path, output_folder: Path) -> dict:
        """Process single image dan return statistics"""
```

### 3. Compression Engine (`compressor.py`)

**Responsibility**: Core logic untuk image compression

**Key Classes**:

```python
class ImageCompressor:
    """Engine untuk compress images dengan quality preservation"""

    SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.webp'}
    DEFAULT_QUALITY = 85

    def compress_image(self, input_path: Path, output_path: Path) -> dict:
        """
        Compress single image
        Returns: {
            'success': bool,
            'original_size': int,
            'compressed_size': int,
            'reduction_percent': float,
            'error': str (if failed)
        }
        """

    def _optimize_jpeg(self, image, output_path: Path, quality: int):
        """Optimize JPEG dengan quality setting"""

    def _optimize_png(self, image, output_path: Path):
        """Optimize PNG dengan compression"""

    def _optimize_webp(self, image, output_path: Path, quality: int):
        """Optimize WebP format"""

    def _preserve_metadata(self, original_path: Path, output_path: Path):
        """Copy EXIF metadata dari original ke compressed image"""
```

### 4. Utility Module (`utils.py`)

**Responsibility**: Helper functions dan utilities

```python
def format_file_size(size_bytes: int) -> str:
    """Convert bytes ke human-readable format (KB, MB, etc)"""

def is_valid_image(file_path: Path) -> bool:
    """Check apakah file adalah valid image"""

def setup_logging(log_file: str = 'compressor.log'):
    """Setup logging configuration"""

def calculate_reduction(original: int, compressed: int) -> float:
    """Calculate percentage reduction"""
```

## Data Models

### CompressionResult

```python
@dataclass
class CompressionResult:
    """Result dari single image compression"""
    filename: str
    success: bool
    original_size: int
    compressed_size: int
    reduction_percent: float
    error_message: str = None
    processing_time: float = 0.0
```

### CompressionStats

```python
@dataclass
class CompressionStats:
    """Overall statistics untuk batch compression"""
    total_files: int
    successful: int
    failed: int
    total_original_size: int
    total_compressed_size: int
    total_reduction_percent: float
    processing_time: float
    errors: list[str]
```

## Error Handling

### Error Categories

1. **Input Validation Errors**

   - File/folder tidak ditemukan
   - Format file tidak didukung
   - Permission denied

2. **Processing Errors**

   - Corrupt image file
   - Insufficient memory
   - Disk space penuh

3. **Output Errors**
   - Output folder tidak writable
   - File already exists conflicts

### Error Handling Strategy

```python
# Setiap layer menangani error dengan cara berbeda:

# GUI Layer: Tampilkan user-friendly message
try:
    controller.compress_images(input_path, output_path)
except ValidationError as e:
    self.show_error(f"Input tidak valid: {e}")
except Exception as e:
    self.show_error(f"Terjadi kesalahan: {e}")
    logger.exception("Unexpected error")

# Controller Layer: Validate dan convert ke domain errors
def validate_input(self, path):
    if not Path(path).exists():
        raise ValidationError("Path tidak ditemukan")
    if not self._has_images(path):
        raise ValidationError("Tidak ada gambar yang ditemukan")

# Engine Layer: Handle processing errors gracefully
def compress_image(self, input_path, output_path):
    try:
        image = Image.open(input_path)
        # ... compression logic
        return {'success': True, ...}
    except Exception as e:
        logger.error(f"Failed to compress {input_path}: {e}")
        return {'success': False, 'error': str(e)}
```

### Logging Strategy

- **INFO**: Normal operations (start, completion, statistics)
- **WARNING**: Recoverable errors (skip corrupted file)
- **ERROR**: Processing failures dengan details
- **DEBUG**: Detailed processing information

Log file location: `compressor.log` di working directory

## Testing Strategy

### Unit Tests

1. **Compression Engine Tests** (`test_compressor.py`)

   - Test compression untuk setiap format (JPEG, PNG, WebP)
   - Verify quality preservation
   - Test metadata preservation
   - Test error handling untuk corrupt files

2. **Controller Tests** (`test_controller.py`)

   - Test input validation logic
   - Test file discovery dari folder
   - Test batch processing orchestration

3. **Utility Tests** (`test_utils.py`)
   - Test file size formatting
   - Test image validation
   - Test calculation functions

### Integration Tests

1. **End-to-End Workflow** (`test_integration.py`)
   - Test complete flow: select → compress → output
   - Test batch processing dengan multiple files
   - Test error recovery scenarios

### Test Data

- Sample images dalam berbagai format dan ukuran
- Corrupt image files untuk error testing
- Large images untuk memory testing

### Manual Testing Checklist

- [ ] UI responsiveness selama compression
- [ ] Progress bar accuracy
- [ ] Cancel operation functionality
- [ ] Error dialogs display correctly
- [ ] Output files quality verification
- [ ] Cross-platform compatibility (Windows, Linux, macOS)

## Performance Considerations

### Optimization Strategies

1. **Threading**: Jalankan compression di background thread untuk menjaga UI responsive
2. **Memory Management**: Process images satu per satu, bukan load semua ke memory
3. **Batch Size**: Untuk folder besar, process dalam chunks
4. **Quality Settings**: Default 85% quality memberikan balance terbaik antara size dan quality

### Expected Performance

- Single image (5MB): ~1-2 detik
- Batch 100 images: ~2-5 menit (tergantung ukuran)
- Memory usage: ~100-200MB untuk typical operations

## Deployment

### Dependencies

```
pillow>=10.0.0
```

### Installation Steps

1. Install Python 3.8 atau lebih tinggi
2. Install dependencies: `pip install -r requirements.txt`
3. Run aplikasi: `python main.py`

### Packaging (Optional)

Untuk distribusi sebagai executable:

- Windows: PyInstaller untuk create `.exe`
- macOS: py2app untuk create `.app`
- Linux: PyInstaller untuk create binary

## Future Enhancements

1. **Advanced Settings Panel**

   - Adjustable quality slider
   - Format conversion options
   - Resize options

2. **Batch Presets**

   - Save/load compression settings
   - Different profiles (web, print, archive)

3. **Drag & Drop Support**

   - Drag files/folders directly ke window

4. **Preview Feature**

   - Before/after comparison
   - Visual quality assessment

5. **Multi-threading**
   - Parallel processing untuk multiple images
