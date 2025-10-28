"""Application controller untuk Image Compressor"""
import logging
import time
from pathlib import Path
from typing import Callable, List, Tuple
from .compressor import ImageCompressor
from .models import CompressionResult, CompressionStats
from .utils import calculate_reduction

logger = logging.getLogger(__name__)


class ValidationError(Exception):
    """Custom exception untuk validation errors"""
    pass


class CompressionController:
    """Controller untuk orchestrate compression process"""
    
    def __init__(self, progress_callback: Callable = None):
        """Initialize dengan callback ke GUI untuk updates"""
        self.compressor = ImageCompressor()
        self.progress_callback = progress_callback
        self.cancel_flag = False
    
    def validate_input(self, input_path: str) -> Tuple[bool, str]:
        """Validasi input path dan return (is_valid, error_message)"""
        path = Path(input_path)
        
        if not path.exists():
            return False, "Path tidak ditemukan"
        
        if path.is_file():
            if path.suffix.lower() not in self.compressor.SUPPORTED_FORMATS:
                return False, f"Format file tidak didukung. Format yang didukung: {', '.join(self.compressor.SUPPORTED_FORMATS)}"
        elif path.is_dir():
            image_files = self.get_image_files(input_path)
            if not image_files:
                return False, "Tidak ada gambar yang ditemukan di folder"
        else:
            return False, "Input harus berupa file atau folder"
        
        return True, ""
    
    def get_image_files(self, path: str) -> List[Path]:
        """Scan dan return list semua image files dari path"""
        path_obj = Path(path)
        image_files = []
        
        if path_obj.is_file():
            if path_obj.suffix.lower() in self.compressor.SUPPORTED_FORMATS:
                image_files.append(path_obj)
        elif path_obj.is_dir():
            for ext in self.compressor.SUPPORTED_FORMATS:
                image_files.extend(path_obj.glob(f"*{ext}"))
                image_files.extend(path_obj.glob(f"*{ext.upper()}"))
        
        return sorted(set(image_files))
    
    def compress_images(self, input_path: str, output_folder: str = None) -> CompressionStats:
        """Main method untuk start compression process"""
        start_time = time.time()
        self.cancel_flag = False
        
        # Validate input
        is_valid, error_msg = self.validate_input(input_path)
        if not is_valid:
            raise ValidationError(error_msg)
        
        # Get image files
        image_files = self.get_image_files(input_path)
        total_files = len(image_files)
        
        # Setup output folder
        if not output_folder:
            input_path_obj = Path(input_path)
            if input_path_obj.is_file():
                output_folder = str(input_path_obj.parent)
            else:
                output_folder = input_path
        
        output_path = Path(output_folder)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Validate output folder is writable
        if not output_path.exists() or not output_path.is_dir():
            raise ValidationError("Output folder tidak valid")
        
        # Process images
        results = []
        successful = 0
        failed = 0
        total_original_size = 0
        total_compressed_size = 0
        errors = []
        
        for idx, image_file in enumerate(image_files, 1):
            if self.cancel_flag:
                logger.info("Compression cancelled by user")
                break
            
            # Update progress
            if self.progress_callback:
                self.progress_callback(idx, total_files, image_file.name)
            
            # Process image
            result = self._process_single_image(image_file, output_path)
            results.append(result)
            
            if result.success:
                successful += 1
                total_original_size += result.original_size
                total_compressed_size += result.compressed_size
            else:
                failed += 1
                errors.append(f"{result.filename}: {result.error_message}")
        
        # Calculate overall statistics
        total_reduction = calculate_reduction(total_original_size, total_compressed_size)
        processing_time = time.time() - start_time
        
        stats = CompressionStats(
            total_files=total_files,
            successful=successful,
            failed=failed,
            total_original_size=total_original_size,
            total_compressed_size=total_compressed_size,
            total_reduction_percent=total_reduction,
            processing_time=processing_time,
            errors=errors
        )
        
        logger.info(f"Compression completed: {successful}/{total_files} successful in {processing_time:.2f}s")
        return stats
    
    def _process_single_image(self, image_path: Path, output_folder: Path) -> CompressionResult:
        """Process single image dan return statistics"""
        start_time = time.time()
        
        # Generate output path
        output_path = output_folder / f"compressed_{image_path.name}"
        
        # Compress image
        result = self.compressor.compress_image(image_path, output_path)
        processing_time = time.time() - start_time
        
        return CompressionResult(
            filename=image_path.name,
            success=result['success'],
            original_size=result.get('original_size', 0),
            compressed_size=result.get('compressed_size', 0),
            reduction_percent=result.get('reduction_percent', 0.0),
            error_message=result.get('error'),
            processing_time=processing_time
        )
    
    def cancel(self):
        """Cancel ongoing compression"""
        self.cancel_flag = True
