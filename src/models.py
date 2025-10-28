"""Data models untuk Image Compressor"""
from dataclasses import dataclass, field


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
    errors: list = field(default_factory=list)
