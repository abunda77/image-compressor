"""Main entry point untuk Image Compressor"""
import sys
from src.utils import setup_logging
from src.gui import ImageCompressorGUI


def main():
    """Main function"""
    # Setup logging
    setup_logging()
    
    # Create and run GUI
    app = ImageCompressorGUI()
    app.run()


if __name__ == '__main__':
    main()
