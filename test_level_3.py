# test_level_3.py

import pygame
import sys
import random

# Inisialisasi Pygame
pygame.init()

# Pengaturan Layar
UKURAN_UBIN = 40 # Ukuran ubin dalam piksel
JUMLAH_KOLOM = 20  # Lebar
JUMLAH_BARIS = 12  # Tinggi
LEBAR_LAYAR = JUMLAH_KOLOM * UKURAN_UBIN
TINGGI_LAYAR = JUMLAH_BARIS * UKURAN_UBIN + 80  # Tambah ruang untuk info level
LAYAR = pygame.display.set_mode((LEBAR_LAYAR, TINGGI_LAYAR))
pygame.display.set_caption("Game Labirin - Test Level 3")

# Warna
PUTIH = (255, 255, 255)
HITAM = (0, 0, 0)
HIJAU = (0, 128, 0)
BIRU = (0, 0, 255)
MERAH = (255, 0, 0)
EMAS = (255, 215, 0)

# Sistem Level - Hanya Level 3 untuk testing
level_data = {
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
            # Level 3 - Variasi C (Berdasarkan Gambar)
            'labirin': [
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
                [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
                [1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1],
                [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                [1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1],
                [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
                [1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
                [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ],
            'start_options': [[1, 1], [1, 5], [1, 8]],
            'finish': [18, 10]
        }
    ]
}

# Variabel Game State
level_sekarang = 3
total_level = 3
current_level_variant = None

# Sistem Scoring
total_poin = 0
langkah_level = 0
total_langkah = 0
poin_level = []

# Target langkah optimal
target_langkah_optimal = {
    3: 28
}

# Inisialisasi level
labirin_data = None
posisi_pemain = None
posisi_tujuan = None

# Memuat Aset Grafis
try:
    induk_ayam_kanan_img = pygame.image.load('assets/ayam_induk_kanan.png')
    induk_ayam_kiri_img = pygame.image.load('assets/ayam_induk_kiri.png')
    anak_ayam_img = pygame.image.load('assets/ayam_anak.png')
    dinding_img = pygame.image.load('assets/dinding.png')
    
    induk_ayam_kanan_img = pygame.transform.scale(induk_ayam_kanan_img, (UKURAN_UBIN, UKURAN_UBIN))
    induk_ayam_kiri_img = pygame.transform.scale(induk_ayam_kiri_img, (UKURAN_UBIN, UKURAN_UBIN))
    anak_ayam_img = pygame.transform.scale(anak_ayam_img, (UKURAN_UBIN, UKURAN_UBIN))
    dinding_img = pygame.transform.scale(dinding_img, (UKURAN_UBIN, UKURAN_UBIN))

    induk_ayam_sekarang = induk_ayam_kanan_img
except pygame.error as e:
    print(f"Error memuat gambar: {e}")
    sys.exit()

# Definisi Fungsi Menggambar Labirin
def gambar_labirin():
    if labirin_data:
        for y in range(JUMLAH_BARIS):
            for x in range(JUMLAH_KOLOM):
                if labirin_data[y][x] == 1:
                    LAYAR.blit(dinding_img, (x * UKURAN_UBIN, y * UKURAN_UBIN))

# Fungsi untuk menggambar UI
def gambar_ui():
    font = pygame.font.Font(None, 36)
    teks_level = font.render(f"Test Level: {level_sekarang}", True, HITAM)
    LAYAR.blit(teks_level, (10, JUMLAH_BARIS * UKURAN_UBIN + 10))
    
    if current_level_variant is not None:
        variant_char = chr(65 + current_level_variant)
        teks_variant = pygame.font.Font(None, 24).render(f"Variasi: {variant_char}", True, BIRU)
        LAYAR.blit(teks_variant, (250, JUMLAH_BARIS * UKURAN_UBIN + 15))
    
    font_score = pygame.font.Font(None, 28)
    teks_langkah = font_score.render(f"Langkah: {langkah_level}", True, HITAM)
    LAYAR.blit(teks_langkah, (450, JUMLAH_BARIS * UKURAN_UBIN + 10))
    
    target = target_langkah_optimal[level_sekarang]
    warna_target = HIJAU if langkah_level <= target else MERAH
    teks_target = pygame.font.Font(None, 20).render(f"Target: ≤{target}", True, warna_target)
    LAYAR.blit(teks_target, (450, JUMLAH_BARIS * UKURAN_UBIN + 35))

# Fungsi untuk memuat level
def muat_level(level):
    global labirin_data, posisi_pemain, posisi_tujuan, current_level_variant, langkah_level
    
    langkah_level = 0
    
    variants = level_data[level]
    current_level_variant = random.randint(0, len(variants) - 1)
    level_info = variants[current_level_variant]
    print(f"Memuat Level {level} - Variasi {chr(65 + current_level_variant)}")
    
    labirin_data = level_info['labirin']
    
    start_pos = random.choice(level_info['start_options'])
    posisi_pemain = start_pos.copy()
    posisi_tujuan = level_info['finish'].copy()
    print(f"Posisi Acak: Start di {posisi_pemain}, Finish di {posisi_tujuan}")

# Definisi Fungsi Menggambar Karakter
def gambar_karakter():
    if posisi_pemain and posisi_tujuan:
        x_pemain = posisi_pemain[0] * UKURAN_UBIN
        y_pemain = posisi_pemain[1] * UKURAN_UBIN
        LAYAR.blit(induk_ayam_sekarang, (x_pemain, y_pemain))
        
        x_tujuan = posisi_tujuan[0] * UKURAN_UBIN
        y_tujuan = posisi_tujuan[1] * UKURAN_UBIN
        LAYAR.blit(anak_ayam_img, (x_tujuan, y_tujuan))

# Fungsi utama game
def main():
    global langkah_level, induk_ayam_sekarang
    
    muat_level(level_sekarang)
    
    running = True
    level_selesai = False
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    muat_level(level_sekarang)
                    level_selesai = False
                    continue

                if not level_selesai:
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
                    
                    if gerakan_valid and 0 <= y_baru < JUMLAH_BARIS and 0 <= x_baru < JUMLAH_KOLOM:
                        if labirin_data[y_baru][x_baru] == 0:
                            posisi_pemain[0] = x_baru
                            posisi_pemain[1] = y_baru
                            langkah_level += 1

        LAYAR.fill(PUTIH)
        gambar_labirin()
        gambar_karakter()
        gambar_ui()
        
        if posisi_pemain == posisi_tujuan and not level_selesai:
            level_selesai = True
            font = pygame.font.Font(None, 60)
            teks = font.render("Level Selesai!", True, HIJAU)
            teks_rect = teks.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2 - 50))
            LAYAR.blit(teks, teks_rect)
            
            font_small = pygame.font.Font(None, 30)
            teks_reset = font_small.render("Tekan R untuk coba lagi variasi lain", True, BIRU)
            teks_reset_rect = teks_reset.get_rect(center=(LEBAR_LAYAR // 2, TINGGI_LAYAR // 2))
            LAYAR.blit(teks_reset, teks_reset_rect)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
