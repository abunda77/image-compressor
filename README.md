# Image Compressor

Aplikasi desktop berbasis Python untuk mengkompress gambar dengan mempertahankan kualitas visual yang optimal.

## Fitur

- Kompresi gambar format JPEG, PNG, dan WebP
- Pilih file individual atau folder untuk batch processing
- Progress tracking real-time
- Preservasi metadata EXIF
- Antarmuka GUI yang user-friendly dalam Bahasa Indonesia
- Statistik kompresi lengkap

## Instalasi

1. Pastikan Python 3.8+ sudah terinstall
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Cara Menggunakan

Jalankan aplikasi:

```bash
python main.py
```

1. Pilih file gambar atau folder yang berisi gambar
2. (Opsional) Pilih folder output untuk hasil kompresi
3. Klik "Mulai Kompresi"
4. Tunggu hingga proses selesai

## Format yang Didukung

- JPEG (.jpg, .jpeg)
- PNG (.png)
- WebP (.webp)

## Struktur Project

```
image-compressor/
├── src/
│   ├── __init__.py
│   ├── gui.py           # GUI components
│   ├── controller.py    # Application controller
│   ├── compressor.py    # Compression engine
│   ├── models.py        # Data models
│   └── utils.py         # Utility functions
├── main.py              # Entry point
├── requirements.txt     # Dependencies
└── README.md
```

## Kualitas Kompresi

Aplikasi menggunakan quality setting 85% yang memberikan balance optimal antara ukuran file dan kualitas visual.
