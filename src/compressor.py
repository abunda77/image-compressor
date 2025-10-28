"""Compression engine untuk Image Compressor"""
import logging
from pathlib import Path
from PIL import Image

try:
    import piexif
    HAS_PIEXIF = True
except ImportError:
    HAS_PIEXIF = False

logger = logging.getLogger(__name__)


class ImageCompressor:
    """Engine untuk compress images dengan quality preservation"""
    
    SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.webp'}
    DEFAULT_QUALITY = 85
    
    def compress_image(self, input_path: Path, output_path: Path) -> dict:
        """
        Compress single image
        Returns: dict dengan success status dan statistics
        """
        try:
            original_size = input_path.stat().st_size
            
            with Image.open(input_path) as img:
                # Convert RGBA to RGB untuk JPEG
                if img.mode in ('RGBA', 'LA', 'P') and output_path.suffix.lower() in ['.jpg', '.jpeg']:
                    rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    rgb_img.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                    img = rgb_img
                
                # Compress berdasarkan format
                suffix = output_path.suffix.lower()
                if suffix in ['.jpg', '.jpeg']:
                    self._optimize_jpeg(img, output_path, self.DEFAULT_QUALITY)
                elif suffix == '.png':
                    self._optimize_png(img, output_path)
                elif suffix == '.webp':
                    self._optimize_webp(img, output_path, self.DEFAULT_QUALITY)
                else:
                    raise ValueError(f"Format tidak didukung: {suffix}")
            
            # Preserve metadata
            self._preserve_metadata(input_path, output_path)
            
            compressed_size = output_path.stat().st_size
            reduction = ((original_size - compressed_size) / original_size) * 100
            
            logger.info(f"Compressed {input_path.name}: {original_size} -> {compressed_size} bytes ({reduction:.1f}% reduction)")
            
            return {
                'success': True,
                'original_size': original_size,
                'compressed_size': compressed_size,
                'reduction_percent': reduction
            }
            
        except Exception as e:
            logger.error(f"Failed to compress {input_path}: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _optimize_jpeg(self, image: Image.Image, output_path: Path, quality: int):
        """Optimize JPEG dengan quality setting"""
        image.save(
            output_path,
            'JPEG',
            quality=quality,
            optimize=True,
            progressive=True
        )
    
    def _optimize_png(self, image: Image.Image, output_path: Path):
        """Optimize PNG dengan compression"""
        image.save(
            output_path,
            'PNG',
            optimize=True,
            compress_level=9
        )
    
    def _optimize_webp(self, image: Image.Image, output_path: Path, quality: int):
        """Optimize WebP format"""
        image.save(
            output_path,
            'WEBP',
            quality=quality,
            method=6
        )
    
    def _preserve_metadata(self, original_path: Path, output_path: Path):
        """Copy EXIF metadata dari original ke compressed image"""
        if not HAS_PIEXIF:
            return
        
        try:
            if original_path.suffix.lower() in ['.jpg', '.jpeg'] and output_path.suffix.lower() in ['.jpg', '.jpeg']:
                exif_dict = piexif.load(str(original_path))
                exif_bytes = piexif.dump(exif_dict)
                piexif.insert(exif_bytes, str(output_path))
        except Exception as e:
            logger.warning(f"Could not preserve metadata for {original_path.name}: {e}")
