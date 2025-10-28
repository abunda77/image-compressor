# Requirements Document

## Introduction

Aplikasi Image Compressor adalah aplikasi desktop berbasis Python yang memungkinkan pengguna untuk mengkompress gambar menjadi ukuran file yang lebih kecil dengan mempertahankan kualitas visual yang optimal. Aplikasi ini menyediakan antarmuka grafis yang user-friendly untuk memilih file atau folder input, menentukan lokasi output, dan melakukan kompresi batch pada multiple gambar.

## Glossary

- **Image Compressor**: Sistem aplikasi desktop untuk kompresi gambar
- **User**: Pengguna yang mengoperasikan aplikasi
- **Compression Engine**: Komponen yang melakukan proses kompresi gambar
- **GUI**: Graphical User Interface, antarmuka grafis aplikasi
- **Input Source**: File gambar tunggal atau folder yang berisi gambar-gambar
- **Output Folder**: Direktori tujuan untuk menyimpan hasil kompresi
- **Supported Format**: Format gambar yang didukung (JPEG, PNG, WebP)

## Requirements

### Requirement 1

**User Story:** Sebagai user, saya ingin memilih file gambar individual atau folder yang berisi banyak gambar, sehingga saya dapat mengkompress satu atau banyak gambar sekaligus

#### Acceptance Criteria

1. THE Image Compressor SHALL menyediakan tombol untuk memilih file gambar individual
2. THE Image Compressor SHALL menyediakan tombol untuk memilih folder yang berisi gambar
3. WHEN user memilih file individual, THE Image Compressor SHALL menampilkan path file yang dipilih di GUI
4. WHEN user memilih folder, THE Image Compressor SHALL menampilkan path folder yang dipilih di GUI
5. THE Image Compressor SHALL mendukung format gambar JPEG, PNG, dan WebP sebagai input

### Requirement 2

**User Story:** Sebagai user, saya ingin menentukan folder output untuk hasil kompresi, sehingga saya dapat mengorganisir file hasil kompresi sesuai keinginan saya

#### Acceptance Criteria

1. THE Image Compressor SHALL menyediakan tombol untuk memilih folder output
2. WHEN user memilih folder output, THE Image Compressor SHALL menampilkan path folder output di GUI
3. IF folder output tidak dipilih, THEN THE Image Compressor SHALL menggunakan folder yang sama dengan input sebagai default
4. THE Image Compressor SHALL memvalidasi bahwa folder output memiliki permission untuk menulis file

### Requirement 3

**User Story:** Sebagai user, saya ingin mengkompress gambar dengan kualitas visual yang tetap baik, sehingga hasil kompresi masih terlihat bagus meskipun ukuran file lebih kecil

#### Acceptance Criteria

1. THE Compression Engine SHALL mengkompress gambar dengan mempertahankan minimal 85 persen kualitas visual
2. THE Compression Engine SHALL menggunakan algoritma kompresi yang optimal untuk setiap format gambar
3. WHEN kompresi selesai, THE Image Compressor SHALL menampilkan persentase pengurangan ukuran file
4. THE Compression Engine SHALL mempertahankan metadata EXIF dari gambar original
5. THE Compression Engine SHALL mempertahankan dimensi pixel gambar original

### Requirement 4

**User Story:** Sebagai user, saya ingin melihat progress kompresi secara real-time, sehingga saya tahu berapa lama proses akan selesai

#### Acceptance Criteria

1. WHEN proses kompresi dimulai, THE Image Compressor SHALL menampilkan progress bar
2. WHILE kompresi berjalan, THE Image Compressor SHALL memperbarui progress bar secara real-time
3. WHILE kompresi berjalan, THE Image Compressor SHALL menampilkan nama file yang sedang diproses
4. WHEN kompresi selesai, THE Image Compressor SHALL menampilkan notifikasi sukses dengan total file yang diproses

### Requirement 5

**User Story:** Sebagai user, saya ingin antarmuka aplikasi yang sederhana dan mudah dipahami, sehingga saya dapat menggunakan aplikasi tanpa kesulitan

#### Acceptance Criteria

1. THE GUI SHALL menampilkan semua kontrol utama dalam satu window tanpa perlu scrolling
2. THE GUI SHALL menggunakan label yang jelas dalam Bahasa Indonesia untuk setiap kontrol
3. THE GUI SHALL menampilkan tombol "Compress" yang prominent untuk memulai proses
4. THE GUI SHALL menonaktifkan tombol "Compress" sampai input source dipilih
5. THE GUI SHALL menggunakan layout yang terorganisir dengan spacing yang konsisten

### Requirement 6

**User Story:** Sebagai user, saya ingin mendapat feedback jika terjadi error, sehingga saya tahu apa yang salah dan bagaimana memperbaikinya

#### Acceptance Criteria

1. IF input source tidak valid, THEN THE Image Compressor SHALL menampilkan pesan error yang deskriptif
2. IF tidak ada gambar yang ditemukan di folder input, THEN THE Image Compressor SHALL menampilkan pesan informasi
3. IF terjadi error saat kompresi file tertentu, THEN THE Image Compressor SHALL melanjutkan ke file berikutnya dan mencatat error
4. WHEN proses selesai dengan error, THE Image Compressor SHALL menampilkan summary dengan jumlah file sukses dan gagal
5. THE Image Compressor SHALL mencatat semua error ke log file untuk troubleshooting

### Requirement 7

**User Story:** Sebagai user, saya ingin aplikasi dapat memproses banyak gambar sekaligus dengan cepat, sehingga saya tidak perlu menunggu terlalu lama

#### Acceptance Criteria

1. WHEN memproses folder dengan multiple gambar, THE Compression Engine SHALL memproses gambar secara batch
2. THE Compression Engine SHALL mengoptimalkan penggunaan memory untuk menghindari crash pada file besar
3. THE Image Compressor SHALL tetap responsive selama proses kompresi berlangsung
4. THE Image Compressor SHALL memungkinkan user untuk membatalkan proses kompresi yang sedang berjalan
