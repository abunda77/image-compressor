"""Utility functions untuk Image Compressor"""
import logging
from pathlib import Path
from PIL import Image


def format_file_size(size_bytes: int) -> str:
    """Convert bytes ke human-readable format"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def is_valid_image(file_path: Path) -> bool:
    """Check apakah file adalah valid image"""
    try:
        with Image.open(file_path) as img:
            img.verify()
        return True
    except Exception:
        return False


def calculate_reduction(original: int, compressed: int) -> float:
    """Calculate percentage reduction"""
    if original == 0:
        return 0.0
    return ((original - compressed) / original) * 100


def setup_logging(log_file: str = 'compressor.log'):
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
