# main.py

import pygame
import sys
import random
import os

# Fungsi untuk menangani path aset saat dijadikan .exe
def resource_path(relative_path):
    """ Mendapatkan path absolut ke aset, berfungsi untuk mode dev dan PyInstaller """
    try:
        # PyInstaller membuat folder sementara dan menyimpan path di _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Inisialisasi Pygame
pygame.init()
pygame.mixer.init()

# Pengaturan Layar
UKURAN_UBIN = 40
JUMLAH_KOLOM = 20  # Lebar
JUMLAH_BARIS = 12  # Tinggi
LEBAR_LAYAR = JUMLAH_KOLOM * UKURAN_UBIN
TINGGI_LAYAR = JUMLAH_BARIS * UKURAN_UBIN + 80  # Tambah ruang untuk info level
LAYAR = pygame.display.set_mode((LEBAR_LAYAR, TINGGI_LAYAR))
pygame.display.set_icon(pygame.image.load(resource_path('assets/Icon Game.ico')))  # Ganti dengan ikon yang sesuai
pygame.display.set_caption("Game Labirin - Multi Level")

# Warna
PUTIH = (255, 255, 255)
HITAM = (0, 0, 0)
HIJAU = (0, 128, 0)
BIRU = (0, 0, 255)
MERAH = (255, 0, 0)
EMAS = (255, 215, 0)

# Sistem Level - Multiple labirin dengan kesulitan bertingkat dan variasi acak
level_data = {
    1: {
        'labirin': [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        ],
        'start': [1, 1],
        'finish': [18, 10]
    },
    2: [
        {
            # Level 2 - Variasi A
            'labirin': [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1],
                [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1],
                [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1],
                [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ],
            'start': [1, 1],
            'finish': [18, 10]
        },
        {
            # Level 2 - Variasi B
            'labirin': [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1],
                [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1],
                [1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                [1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ],
            'start': [1, 1],
            'finish': [18, 10]
        }
    ],
    3: [
        {
            # Level 3 - Variasi A
            'labirin': [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1],
                [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
                [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                [1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1],
                [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ],
            'start_options': [[1, 1], [5, 6], [1, 8]],
            'finish': [13, 9]
        },
        {
            # Level 3 - Variasi B
            'labirin': [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
                [1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
                [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ],
            'start_options': [[1, 1], [1, 5], [13, 3]],
            'finish': [18, 10]        
        },
        {
            # Level 3 - Variasi C (Extra challenging)
            'labirin': [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1],
                [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
                [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1],
                [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ],
            'start_options': [[5, 1], [18, 5], [10, 1]],
            'finish': [1, 10]
        }
    ]
}

# Variabel Game State
level_sekarang = 1
total_level = 3
current_level_variant = None  # Untuk menyimpan variasi level yang dipilih

# Sistem Scoring
total_poin = 0
langkah_level = 0  # Langkah untuk level saat ini
total_langkah = 0  # Total langkah seluruh game
poin_level = []    # Menyimpan poin setiap level

# Target langkah optimal untuk setiap level (untuk menentukan poin)
target_langkah_optimal = {
    1: 30,  # Level 1 - jalur optimal sekitar 25 langkah
    2: 30,  # Level 2 - jalur optimal sekitar 35 langkah  
    3: 30   # Level 3 - Target diubah menjadi 30 langkah
}

# Inisialisasi level pertama
labirin_data = level_data[level_sekarang]['labirin']

# Posisi Karakter dan Tujuan
posisi_pemain = level_data[level_sekarang]['start'].copy()
posisi_tujuan = level_data[level_sekarang]['finish'].copy()

# Memuat Aset
try:
    induk_ayam_kanan_img = pygame.image.load(resource_path('assets/ayam_induk_kanan.png'))
    induk_ayam_kiri_img = pygame.image.load(resource_path('assets/ayam_induk_kiri.png'))
    anak_ayam_img = pygame.image.load(resource_path('assets/ayam_anak.png'))
    dinding_img = pygame.image.load(resource_path('assets/dinding.png'))
    
    induk_ayam_kanan_img = pygame.transform.scale(induk_ayam_kanan_img, (UKURAN_UBIN, UKURAN_UBIN))
    induk_ayam_kiri_img = pygame.transform.scale(induk_ayam_kiri_img, (UKURAN_UBIN, UKURAN_UBIN))
    anak_ayam_img = pygame.transform.scale(anak_ayam_img, (UKURAN_UBIN, UKURAN_UBIN))
    dinding_img = pygame.transform.scale(dinding_img, (UKURAN_UBIN, UKURAN_UBIN))

    # Gambar default saat mulai
    induk_ayam_sekarang = induk_ayam_kanan_img

    # Memuat musik background
    pygame.mixer.music.load(resource_path('assets/Background Music.mp3'))
    volume = 0.3 # volume musik background
    move_sound = pygame.mixer.Sound(resource_path('assets/Move sound.mp3'))
    volume_move_sound = 0.2  # volume suara gerakan
except pygame.error as e:
    print(f"Error memuat aset: {e}")
    sys.exit()

# Definisi Fungsi Menggambar Labirin
def gambar_labirin():
    for y in range(JUMLAH_BARIS):
        for x in range(JUMLAH_KOLOM):
            if labirin_data[y][x] == 1:
                # Menggunakan asset dinding.png
                LAYAR.blit(dinding_img, (x * UKURAN_UBIN, y * UKURAN_UBIN))

# Fungsi untuk menggambar UI info level
def gambar_ui():
    font = pygame.font.Font(None, 36)
    teks_level = font.render(f"Level: {level_sekarang}/{total_level}", True, HITAM)
    LAYAR.blit(teks_level, (10, JUMLAH_BARIS * UKURAN_UBIN + 10))
    
    # Tampilkan info variasi jika ada
    if current_level_variant is not None and level_sekarang > 1:
        variant_char = chr(65 + current_level_variant)  # A, B, C, etc.
        teks_variant = pygame.font.Font(None, 24).render(f"Variasi: {variant_char}", True, BIRU)
        LAYAR.blit(teks_variant, (200, JUMLAH_BARIS * UKURAN_UBIN + 15))
    
    # Tampilkan informasi scoring
    font_score = pygame.font.Font(None, 28)
    teks_langkah = font_score.render(f"Langkah: {langkah_level}", True, HITAM)
    LAYAR.blit(teks_langkah, (350, JUMLAH_BARIS * UKURAN_UBIN + 10))
    
    teks_poin = font_score.render(f"Total Poin: {total_poin}", True, EMAS)
    LAYAR.blit(teks_poin, (500, JUMLAH_BARIS * UKURAN_UBIN + 10))
    
    # Tampilkan target optimal
    target = target_langkah_optimal[level_sekarang]
    warna_target = HIJAU if langkah_level <= target else MERAH
    teks_target = pygame.font.Font(None, 20).render(f"Target: ≤{target} langkah", True, warna_target)
    LAYAR.blit(teks_target, (350, JUMLAH_BARIS * UKURAN_UBIN + 35))
    
    teks_instruksi = pygame.font.Font(None, 24).render("Gunakan panah untuk bergerak efisien!", True, HITAM)
    LAYAR.blit(teks_instruksi, (10, JUMLAH_BARIS * UKURAN_UBIN + 50))

# Fungsi untuk menghitung poin berdasarkan efisiensi
def hitung_poin_level(level, langkah_actual):
    target = target_langkah_optimal[level]
    base_poin = 1000  # Poin dasar untuk menyelesaikan level
    
    if langkah_actual <= target:
        # Bonus untuk efisiensi
        efisiensi_bonus = int((target - langkah_actual + 1) * 30)
        total_poin_level = base_poin + efisiensi_bonus
        grade = "★★★ EXCELLENT!"
    elif langkah_actual <= target * 1.5:
        # Poin normal dengan sedikit pengurangan
        pengurangan = int((langkah_actual - target) * 30)
        total_poin_level = max(base_poin - pengurangan, 500)
        grade = "★★ GOOD"
    else:
        # Poin rendah untuk pergerakan tidak efisien
        pengurangan = int((langkah_actual - target) * 30)
        total_poin_level = max(base_poin - pengurangan, 200)
        grade = "★ NEEDS IMPROVEMENT"
    
    return total_poin_level, grade

# Fungsi untuk memuat level baru dengan randomisasi
def muat_level(level):
    global labirin_data, posisi_pemain, posisi_tujuan, current_level_variant, langkah_level
    
    # Reset langkah untuk level baru
    langkah_level = 0
    
    if level == 1:
        # Level 1 tidak ada variasi
        level_info = level_data[level]
        current_level_variant = None
        labirin_data = level_info['labirin']
        posisi_pemain = level_info['start'].copy()
        posisi_tujuan = level_info['finish'].copy()
    else:
        # Level 2 dan 3 memiliki variasi, pilih secara acak
        variants = level_data[level]
        current_level_variant = random.randint(0, len(variants) - 1)
        level_info = variants[current_level_variant]
        print(f"Level {level} - Memuat variasi {chr(65 + current_level_variant)}")
        
        labirin_data = level_info['labirin']
        
        # Logika baru untuk Level 3 dengan start/finish acak
        if level == 3 and 'start_options' in level_info:
            start_pos = random.choice(level_info['start_options'])
            posisi_pemain = start_pos.copy()
            posisi_tujuan = level_info['finish'].copy()
            print(f"Posisi Acak: Start di {posisi_pemain}, Finish di {posisi_tujuan}")
        else:
            # Fallback untuk Level 2 atau jika Level 3 tidak punya opsi
            posisi_pemain = level_info['start'].copy()
            posisi_tujuan = level_info['finish'].copy()

# Definisi Fungsi Menggambar Karakter
def gambar_karakter():
    x_pemain = posisi_pemain[0] * UKURAN_UBIN
    y_pemain = posisi_pemain[1] * UKURAN_UBIN
    LAYAR.blit(induk_ayam_sekarang, (x_pemain, y_pemain))
    
    x_tujuan = posisi_tujuan[0] * UKURAN_UBIN
    y_tujuan = posisi_tujuan[1] * UKURAN_UBIN
    LAYAR.blit(anak_ayam_img, (x_tujuan, y_tujuan))

# Fungsi utama game
def main():
    global level_sekarang, langkah_level, total_langkah, total_poin, induk_ayam_sekarang
    
    # Mainkan musik background dengan looping
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(volume)

    running = True
    menang = False
    transisi_level = False
    waktu_transisi = 0
    poin_level_sekarang = 0
    grade_level_sekarang = ""
    level_selesai = False  # Flag untuk mencegah penghitungan poin berulang
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN and not menang and not transisi_level:
                x_baru, y_baru = posisi_pemain[0], posisi_pemain[1]
                gerakan_valid = False
                
                if event.key == pygame.K_UP:
                    y_baru -= 1
                    gerakan_valid = True
                elif event.key == pygame.K_DOWN:
                    y_baru += 1
                    gerakan_valid = True
                elif event.key == pygame.K_LEFT:
                    x_baru -= 1
                    gerakan_valid = True
                    induk_ayam_sekarang = induk_ayam_kiri_img
                elif event.key == pygame.K_RIGHT:
                    x_baru += 1
                    gerakan_valid = True
                    induk_ayam_sekarang = induk_ayam_kanan_img
                
                # Proses pergerakan dan hitung langkah
                if gerakan_valid and 0 <= y_baru < JUMLAH_BARIS and 0 <= x_baru < JUMLAH_KOLOM:
                    if labirin_data[y_baru][x_baru] == 0:
                        posisi_pemain[0] = x_baru
                        posisi_pemain[1] = y_baru
                        langkah_level += 1
                        total_langkah += 1
                        level_selesai = False  # Reset flag saat bergerak
                        move_sound.play()
                        move_sound.set_volume(volume_move_sound)
            
            # Reset game dengan R
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                level_sekarang = 1
                langkah_level = 0
                total_langkah = 0
                total_poin = 0
                poin_level.clear()
                muat_level(level_sekarang)
                menang = False
                transisi_level = False
                level_selesai = False

        LAYAR.fill(PUTIH)
        
        gambar_labirin()
        gambar_karakter()
        gambar_ui()
        
        # Cek kemenangan - hanya sekali per level
        if posisi_pemain == posisi_tujuan and not transisi_level and not menang and not level_selesai:
            # Hitung poin untuk level yang selesai
            poin_level_sekarang, grade_level_sekarang = hitung_poin_level(level_sekarang, langkah_level)
            total_poin += poin_level_sekarang
            poin_level.append({
                'level': level_sekarang,
                'langkah': langkah_level,
                'poin': poin_level_sekarang,
                'grade': grade_level_sekarang
            })
            
            print(f"Level {level_sekarang} selesai! Langkah: {langkah_level}, Poin: {poin_level_sekarang}, Grade: {grade_level_sekarang}")
            level_selesai = True  # Set flag untuk mencegah penghitungan berulang
            
            if level_sekarang < total_level:
                transisi_level = True
                waktu_transisi = pygame.time.get_ticks()
            else:
                menang = True
        
        # Tampilkan pesan transisi level
        if transisi_level:
            font = pygame.font.Font(None, 48)
            teks = font.render(f"Level {level_sekarang} Selesai!", True, HIJAU)
            teks_rect = teks.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 - 60))
            
            # Background untuk teks
            background_rect = pygame.Rect(0, 0, teks_rect.width + 40, teks_rect.height + 140)
            background_rect.center = (LEBAR_LAYAR // 2, TINGGI_LAYAR // 2)
            pygame.draw.rect(LAYAR, PUTIH, background_rect)
            pygame.draw.rect(LAYAR, HITAM, background_rect, 3)
            
            LAYAR.blit(teks, teks_rect)
            
            # Tampilkan hasil scoring level
            font_medium = pygame.font.Font(None, 32)
            teks_langkah = font_medium.render(f"Langkah: {langkah_level} / Target: {target_langkah_optimal[level_sekarang]}", True, HITAM)
            teks_langkah_rect = teks_langkah.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 - 20))
            LAYAR.blit(teks_langkah, teks_langkah_rect)
            
            teks_poin = font_medium.render(f"Poin: +{poin_level_sekarang}", True, EMAS)
            teks_poin_rect = teks_poin.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 + 5))
            LAYAR.blit(teks_poin, teks_poin_rect)
            
            teks_grade = pygame.font.Font(None, 28).render(grade_level_sekarang, True, HIJAU)
            teks_grade_rect = teks_grade.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 + 30))
            LAYAR.blit(teks_grade, teks_grade_rect)
            
            # Tampilkan info randomisasi jika bukan level terakhir
            if level_sekarang < total_level:
                teks_random = pygame.font.Font(None, 24).render("Loading level berikutnya...", True, BIRU)
                teks_random_rect = teks_random.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 + 55))
                LAYAR.blit(teks_random, teks_random_rect)
            
            # Pindah ke level berikutnya setelah 3 detik (lebih lama untuk melihat scoring)
            if pygame.time.get_ticks() - waktu_transisi > 3000:
                level_sekarang += 1
                muat_level(level_sekarang)
                transisi_level = False
                level_selesai = False  # Reset flag untuk level baru
        
        # Tampilkan pesan kemenangan final
        if menang:
            font = pygame.font.Font(None, 48)
            teks = font.render("Selamat! Semua Level Selesai!", True, HIJAU)
            teks_rect = teks.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 - 80))
            
            # Background untuk teks
            background_rect = pygame.Rect(0, 0, teks_rect.width + 40, teks_rect.height + 300)
            background_rect.center = (LEBAR_LAYAR // 2, TINGGI_LAYAR // 2)
            pygame.draw.rect(LAYAR, PUTIH, background_rect)
            pygame.draw.rect(LAYAR, HITAM, background_rect, 3)
            
            LAYAR.blit(teks, teks_rect)
            
            # Tampilkan ringkasan scoring final
            font_medium = pygame.font.Font(None, 36)
            teks_total_poin = font_medium.render(f"Total Poin: {total_poin}", True, EMAS)
            teks_total_poin_rect = teks_total_poin.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 - 40))
            LAYAR.blit(teks_total_poin, teks_total_poin_rect)
            
            teks_total_langkah = font_medium.render(f"Total Langkah: {total_langkah}", True, HITAM)
            teks_total_langkah_rect = teks_total_langkah.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 - 10))
            LAYAR.blit(teks_total_langkah, teks_total_langkah_rect)
            
            # Tampilkan grade keseluruhan
            if total_poin >= 3300:
                grade_final = "*** :) MASTER NAVIGATOR!"
                warna_grade = EMAS
            elif total_poin >= 2800:
                grade_final = "*** EXCELLENT PLAYER!"
                warna_grade = HIJAU
            elif total_poin >= 2000:
                grade_final = "** GOOD EFFORT!"
                warna_grade = BIRU
            else:
                grade_final = "* KEEP PRACTICING!"
                warna_grade = MERAH
                
            teks_grade_final = pygame.font.Font(None, 32).render(grade_final, True, warna_grade)
            teks_grade_final_rect = teks_grade_final.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 + 20))
            LAYAR.blit(teks_grade_final, teks_grade_final_rect)
            
            # Tampilkan breakdown per level
            y_offset = 50
            font_small = pygame.font.Font(None, 24)
            for i, level_result in enumerate(poin_level):
                teks_breakdown = font_small.render(
                    f"Level {level_result['level']}: {level_result['langkah']} langkah → {level_result['poin']} poin", 
                    True, HITAM
                )
                teks_breakdown_rect = teks_breakdown.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 + y_offset + (i * 20)))
                LAYAR.blit(teks_breakdown, teks_breakdown_rect)
            
            font_small = pygame.font.Font(None, 28)
            teks_reset = font_small.render("Tekan R untuk main lagi", True, BIRU)
            teks_reset_rect = teks_reset.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 + 110))
            LAYAR.blit(teks_reset, teks_reset_rect)
        
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()