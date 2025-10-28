"""GUI untuk Image Compressor"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import logging
from pathlib import Path
from .controller import CompressionController, ValidationError
from .utils import format_file_size

logger = logging.getLogger(__name__)


class ImageCompressorGUI:
    """Main GUI window untuk aplikasi"""
    
    def __init__(self):
        """Initialize main window dan semua widgets"""
        self.root = tk.Tk()
        self.root.title("Image Compressor")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        
        self.controller = CompressionController(progress_callback=self.update_progress)
        
        self.input_path = tk.StringVar()
        self.output_path = tk.StringVar()
        self.status_text = tk.StringVar(value="Siap untuk memproses")
        self.is_processing = False
        
        self.create_widgets()
    
    def create_widgets(self):
        """Membuat dan mengatur layout semua UI elements"""
        # Main frame dengan padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Input Source Section
        ttk.Label(main_frame, text="Input Source:", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, sticky=tk.W, pady=(0, 5)
        )
        
        input_entry = ttk.Entry(main_frame, textvariable=self.input_path, width=60, state='readonly')
        input_entry.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        btn_frame1 = ttk.Frame(main_frame)
        btn_frame1.grid(row=2, column=0, columnspan=3, sticky=tk.W, pady=(0, 20))
        
        self.btn_select_file = ttk.Button(btn_frame1, text="Pilih File", command=self.select_input_file)
        self.btn_select_file.pack(side=tk.LEFT, padx=(0, 10))
        
        self.btn_select_folder = ttk.Button(btn_frame1, text="Pilih Folder", command=self.select_input_folder)
        self.btn_select_folder.pack(side=tk.LEFT)
        
        # Output Folder Section
        ttk.Label(main_frame, text="Output Folder:", font=('Arial', 10, 'bold')).grid(
            row=3, column=0, sticky=tk.W, pady=(0, 5)
        )
        
        output_entry = ttk.Entry(main_frame, textvariable=self.output_path, width=60, state='readonly')
        output_entry.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.btn_select_output = ttk.Button(main_frame, text="Pilih Folder Output", command=self.select_output_folder)
        self.btn_select_output.grid(row=5, column=0, sticky=tk.W, pady=(0, 20))
        
        # Progress Section
        ttk.Label(main_frame, text="Progress:", font=('Arial', 10, 'bold')).grid(
            row=6, column=0, sticky=tk.W, pady=(0, 5)
        )
        
        self.progress_bar = ttk.Progressbar(main_frame, length=560, mode='determinate')
        self.progress_bar.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        status_label = ttk.Label(main_frame, textvariable=self.status_text, foreground='blue')
        status_label.grid(row=8, column=0, columnspan=3, sticky=tk.W, pady=(0, 20))
        
        # Control Buttons
        btn_frame2 = ttk.Frame(main_frame)
        btn_frame2.grid(row=9, column=0, columnspan=3, pady=(10, 0))
        
        self.btn_compress = ttk.Button(
            btn_frame2, 
            text="Mulai Kompresi", 
            command=self.start_compression,
            state='disabled'
        )
        self.btn_compress.pack(side=tk.LEFT, padx=(0, 10))
        
        self.btn_cancel = ttk.Button(
            btn_frame2,
            text="Batal",
            command=self.cancel_compression,
            state='disabled'
        )
        self.btn_cancel.pack(side=tk.LEFT)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
    
    def select_input_file(self):
        """Handler untuk tombol pilih file"""
        filetypes = (
            ('Image files', '*.jpg *.jpeg *.png *.webp'),
            ('JPEG files', '*.jpg *.jpeg'),
            ('PNG files', '*.png'),
            ('WebP files', '*.webp'),
            ('All files', '*.*')
        )
        
        filename = filedialog.askopenfilename(
            title='Pilih File Gambar',
            filetypes=filetypes
        )
        
        if filename:
            self.input_path.set(filename)
            self.btn_compress.config(state='normal')
            
            # Set default output folder
            if not self.output_path.get():
                self.output_path.set(str(Path(filename).parent))
    
    def select_input_folder(self):
        """Handler untuk tombol pilih folder"""
        folder = filedialog.askdirectory(title='Pilih Folder')
        
        if folder:
            self.input_path.set(folder)
            self.btn_compress.config(state='normal')
            
            # Set default output folder
            if not self.output_path.get():
                self.output_path.set(folder)
    
    def select_output_folder(self):
        """Handler untuk tombol pilih output folder"""
        folder = filedialog.askdirectory(title='Pilih Folder Output')
        
        if folder:
            self.output_path.set(folder)
    
    def start_compression(self):
        """Handler untuk tombol compress"""
        if self.is_processing:
            return
        
        input_path = self.input_path.get()
        output_path = self.output_path.get()
        
        if not input_path:
            self.show_error("Silakan pilih file atau folder input terlebih dahulu")
            return
        
        # Validate input
        is_valid, error_msg = self.controller.validate_input(input_path)
        if not is_valid:
            self.show_error(error_msg)
            return
        
        # Disable controls
        self.is_processing = True
        self.btn_compress.config(state='disabled')
        self.btn_select_file.config(state='disabled')
        self.btn_select_folder.config(state='disabled')
        self.btn_select_output.config(state='disabled')
        self.btn_cancel.config(state='normal')
        
        # Reset progress
        self.progress_bar['value'] = 0
        self.status_text.set("Memulai kompresi...")
        
        # Run compression in background thread
        thread = threading.Thread(
            target=self._run_compression,
            args=(input_path, output_path),
            daemon=True
        )
        thread.start()
    
    def _run_compression(self, input_path: str, output_path: str):
        """Run compression di background thread"""
        try:
            stats = self.controller.compress_images(input_path, output_path)
            self.root.after(0, self.show_completion, stats)
        except ValidationError as e:
            self.root.after(0, self.show_error, str(e))
        except Exception as e:
            logger.exception("Unexpected error during compression")
            self.root.after(0, self.show_error, f"Terjadi kesalahan: {str(e)}")
        finally:
            self.root.after(0, self._reset_ui)
    
    def cancel_compression(self):
        """Cancel ongoing compression"""
        self.controller.cancel()
        self.status_text.set("Membatalkan...")
        self.btn_cancel.config(state='disabled')
    
    def update_progress(self, current: int, total: int, filename: str):
        """Update progress bar dan status label"""
        progress = (current / total) * 100
        self.progress_bar['value'] = progress
        self.status_text.set(f"Memproses ({current}/{total}): {filename}")
        self.root.update_idletasks()
    
    def show_completion(self, stats):
        """Tampilkan dialog completion dengan statistics"""
        original_size_str = format_file_size(stats.total_original_size)
        compressed_size_str = format_file_size(stats.total_compressed_size)
        
        message = f"""Kompresi selesai!

Total file: {stats.total_files}
Berhasil: {stats.successful}
Gagal: {stats.failed}

Ukuran original: {original_size_str}
Ukuran compressed: {compressed_size_str}
Pengurangan: {stats.total_reduction_percent:.1f}%

Waktu proses: {stats.processing_time:.2f} detik"""
        
        if stats.errors:
            message += f"\n\nError:\n" + "\n".join(stats.errors[:5])
            if len(stats.errors) > 5:
                message += f"\n... dan {len(stats.errors) - 5} error lainnya"
        
        messagebox.showinfo("Kompresi Selesai", message)
    
    def show_error(self, message: str):
        """Tampilkan error message dialog"""
        messagebox.showerror("Error", message)
    
    def _reset_ui(self):
        """Reset UI state setelah processing selesai"""
        self.is_processing = False
        self.btn_compress.config(state='normal')
        self.btn_select_file.config(state='normal')
        self.btn_select_folder.config(state='normal')
        self.btn_select_output.config(state='normal')
        self.btn_cancel.config(state='disabled')
        self.progress_bar['value'] = 0
        self.status_text.set("Siap untuk memproses")
    
    def run(self):
        """Start aplikasi"""
        self.root.mainloop()
