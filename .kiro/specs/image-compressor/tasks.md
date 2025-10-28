# Implementation Plan

- [ ] 1. Setup project structure dan dependencies

  - Buat struktur folder project (src, tests)
  - Buat requirements.txt dengan Pillow dependency
  - Buat main.py sebagai entry point aplikasi
  - Setup logging configuration
  - _Requirements: 6.5_

- [ ] 2. Implement utility module

  - Buat utils.py dengan helper functions
  - Implement format_file_size() untuk convert bytes ke human-readable format
  - Implement is_valid_image() untuk validasi file gambar
  - Implement calculate_reduction() untuk hitung persentase pengurangan
  - Implement setup_logging() untuk konfigurasi logging
  - _Requirements: 6.5, 3.3_

- [ ] 3. Implement compression engine core

  - Buat compressor.py dengan class ImageCompressor
  - Implement compress_image() method sebagai main entry point
  - Implement \_optimize_jpeg() untuk kompresi JPEG dengan quality 85%
  - Implement \_optimize_png() untuk kompresi PNG dengan optimization
  - Implement \_optimize_webp() untuk kompresi WebP format
  - Implement \_preserve_metadata() untuk copy EXIF data
  - _Requirements: 3.1, 3.2, 3.4, 3.5, 1.5_

- [ ] 4. Implement data models

  - Buat models.py dengan dataclass definitions
  - Implement CompressionResult dataclass untuk single image result
  - Implement CompressionStats dataclass untuk batch statistics
  - _Requirements: 3.3, 4.4_

- [ ] 5. Implement application controller

  - Buat controller.py dengan class CompressionController
  - Implement validate_input() untuk validasi input path
  - Implement get_image_files() untuk scan dan filter image files dari folder
  - Implement compress_images() sebagai main orchestration method
  - Implement \_process_single_image() untuk process individual image dengan error handling
  - Implement callback mechanism untuk update GUI progress
  - _Requirements: 1.4, 1.5, 2.4, 4.2, 4.3, 6.1, 6.2, 6.3, 6.4, 7.1, 7.2_

- [ ] 6. Implement GUI main window structure

  - Buat gui.py dengan class ImageCompressorGUI
  - Setup main window dengan title dan size yang appropriate
  - Implement create_widgets() untuk initialize semua UI components
  - Setup window layout dengan proper spacing dan padding
  - _Requirements: 5.1, 5.2, 5.5_

- [ ] 7. Implement input selection UI components

  - Implement input source section dengan Entry widget dan label
  - Implement select_input_file() method dengan file dialog untuk pilih single file
  - Implement select_input_folder() method dengan folder dialog untuk pilih folder
  - Add file type filter untuk file dialog (JPEG, PNG, WebP)
  - Update input path display ketika user memilih file/folder
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5_

- [ ] 8. Implement output selection UI components

  - Implement output folder section dengan Entry widget dan label
  - Implement select_output_folder() method dengan folder dialog
  - Update output path display ketika user memilih folder
  - Set default output folder sama dengan input jika tidak dipilih
  - _Requirements: 2.1, 2.2, 2.3, 2.4_

- [ ] 9. Implement progress tracking UI

  - Add Progressbar widget untuk visual progress
  - Add Label widget untuk status text (current file being processed)
  - Implement update_progress() method untuk update progress bar dan status
  - Calculate dan display percentage completion
  - _Requirements: 4.1, 4.2, 4.3_

- [ ] 10. Implement compression control and threading

  - Add "Mulai Kompresi" button dengan proper styling
  - Implement start_compression() method yang validate input sebelum start
  - Implement threading untuk run compression di background thread
  - Disable compress button saat tidak ada input selected
  - Enable/disable UI controls appropriately during processing
  - _Requirements: 5.3, 5.4, 7.3_

- [ ] 11. Implement completion and error dialogs

  - Implement show_completion() method dengan messagebox untuk success
  - Display statistics (total files, success/failed count, size reduction)
  - Implement show_error() method dengan messagebox untuk errors
  - Format error messages dengan user-friendly Bahasa Indonesia
  - _Requirements: 4.4, 6.1, 6.2, 6.3, 6.4_

- [ ] 12. Integrate all components in main.py

  - Import semua modules (gui, controller, compressor)
  - Initialize ImageCompressorGUI
  - Wire GUI callbacks ke controller methods
  - Setup proper error handling di application level
  - Add main entry point dengan if **name** == '**main**'
  - _Requirements: All_

- [ ] 13. Add cancel functionality

  - Add "Batal" button yang muncul saat processing
  - Implement cancel flag di controller
  - Check cancel flag di compression loop
  - Cleanup dan show cancellation message ketika cancelled
  - _Requirements: 7.4_

- [ ] 14. Create test files and test data

  - Buat folder tests/ dengan **init**.py
  - Create sample images dalam berbagai format untuk testing
  - Create corrupt image file untuk error testing
  - _Requirements: All_

- [ ] 15. Write unit tests untuk compression engine

  - Buat test_compressor.py
  - Test compress_image() untuk JPEG format
  - Test compress_image() untuk PNG format
  - Test compress_image() untuk WebP format
  - Test metadata preservation
  - Test error handling untuk corrupt files
  - _Requirements: 3.1, 3.2, 3.4, 3.5_

- [ ] 16. Write unit tests untuk controller

  - Buat test_controller.py
  - Test validate_input() dengan valid dan invalid paths
  - Test get_image_files() untuk scan folder
  - Test batch processing logic
  - Test error handling scenarios
  - _Requirements: 6.1, 6.2, 6.3, 7.1_

- [ ] 17. Write unit tests untuk utilities
  - Buat test_utils.py
  - Test format_file_size() dengan berbagai input sizes
  - Test is_valid_image() dengan valid dan invalid files
  - Test calculate_reduction() calculations
  - _Requirements: 3.3_
