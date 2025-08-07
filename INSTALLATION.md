# Panduan Instalasi dan Menjalankan Game

Dokumen ini berisi panduan langkah demi langkah untuk menjalankan game dari kode sumber (`.py`) dan cara mengemasnya menjadi aplikasi mandiri (`.exe`).

---

## Bagian 1: Menjalankan Game dari Kode Sumber

Metode ini cocok untuk pengembangan dan pengujian. Anda memerlukan Python dan Pygame terinstal di komputer Anda.

### Langkah 1: Persiapan
Pastikan Anda sudah menginstal **Python** (versi 3.8 atau lebih baru) di sistem Anda.

### Langkah 2: Buka Terminal
Buka terminal atau Command Prompt di direktori utama proyek ini (folder yang berisi file `Main.py`).

### Langkah 3: Instal Pygame
Jalankan perintah berikut di terminal untuk menginstal library Pygame:
```bash
pip install pygame
```

### Langkah 4: Jalankan Game
Setelah instalasi selesai, jalankan game dengan perintah berikut:
```bash
python Main.py
```
Jendela game akan muncul dan Anda bisa langsung bermain.

---

## Bagian 2: Mengemas Game Menjadi Aplikasi (.exe)

Metode ini akan mengubah game Anda menjadi satu file `.exe` yang dapat dijalankan di komputer Windows lain tanpa perlu menginstal Python atau Pygame.

### Langkah 1: Instal PyInstaller
PyInstaller adalah alat yang akan kita gunakan untuk mengemas aplikasi. Instal dengan perintah berikut di terminal:
```bash
pip install pyinstaller
```

### Langkah 2: Pastikan Kode Menggunakan `resource_path`
Sangat penting untuk memastikan kode Anda dapat menemukan file aset (gambar, suara) setelah menjadi `.exe`. Pastikan fungsi `resource_path` ada di file `Main.py` Anda dan digunakan setiap kali memuat aset.

**Contoh Fungsi:**
```python
import sys
import os

def resource_path(relative_path):
    """ Mendapatkan path absolut ke aset, berfungsi untuk mode dev dan PyInstaller """
    try:
        # PyInstaller membuat folder sementara dan menyimpan path di _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
```

**Contoh Penggunaan:**
```python
# Ganti ini:
# induk_ayam_img = pygame.image.load('assets/ayam_induk.png')

# Menjadi ini:
induk_ayam_img = pygame.image.load(resource_path('assets/ayam_induk.png'))
```

### Langkah 3: Jalankan Perintah PyInstaller
Buka terminal di direktori utama proyek, lalu jalankan perintah lengkap di bawah ini. Perintah ini akan mengemas skrip, ikon, dan semua aset menjadi satu file.

```bash
pyinstaller --onefile --windowed --name "GameLabirin" --icon="assets/Icon Game.ico" --add-data "assets;assets" Main.py
```

**Penjelasan Perintah:**
- `--onefile`: Mengemas semuanya menjadi **satu file .exe**.
- `--windowed`: Menghilangkan jendela konsol hitam saat aplikasi dijalankan.
- `--name "GameLabirin"`: Memberi nama pada file `.exe` Anda.
- `--icon="assets/Icon Game.ico"`: Menetapkan ikon untuk aplikasi.
- `--add-data "assets;assets"`: **Paling penting.** Menyalin folder `assets` ke dalam paket aplikasi.
- `Main.py`: File utama yang akan dieksekusi.

### Langkah 4: Temukan Aplikasi Anda
Setelah proses selesai, PyInstaller akan membuat folder baru bernama `dist`. Di dalamnya, Anda akan menemukan file `GameLabirin.exe`. File inilah yang dapat Anda bagikan dan