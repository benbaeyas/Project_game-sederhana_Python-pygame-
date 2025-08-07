# Game Labirin - Multi Level dengan Randomisasi & Sistem Scoring

## Deskripsi
Game labirin edukasi dengan sistem multi-level yang menantang, fitur randomisasi, dan **sistem scoring berbasis efisiensi**. Pemain mengendalikan ayam induk untuk mencari anak ayamnya melalui berbagai tingkat kesulitan labirin dengan variasi yang berbeda setiap permainan. Semakin efisien pergerakan, semakin tinggi poin yang didapat!


### � Sistem Scoring Berbasis Efisiensi
- **Poin Dasar**: 1000 poin per level yang diselesaikan
- **Bonus Efisiensi**: Hingga +1300 poin untuk pergerakan optimal
- **Target Langkah Optimal**:
  - Level 1: ≤30 langkah (jalur tutorial)
  - Level 2: ≤30 langkah (jalur menengah)  
  - Level 3: ≤30 langkah (jalur expert)
- **Sistem Grading**:
  - ★★★ EXCELLENT: Mencapai/di bawah target optimal
  - ★★ GOOD: 1-1.5x target optimal
  - ★ NEEDS IMPROVEMENT: Di atas 1.5x target optimal

### 🎯 Feedback Real-time
- **Counter Langkah**: Menampilkan jumlah langkah saat ini
- **Target Indicator**: Menunjukkan target optimal dengan indikator warna
- **Total Poin**: Akumulasi poin sepanjang permainan
- **Grade Per Level**: Evaluasi performa setiap level
- **Final Grade**: Evaluasi keseluruhan berdasarkan total poin

### �🎮 Layout Horizontal
- Ukuran layar: 800x560 piksel (20x12 grid)
- Layout horizontal yang lebih nyaman untuk bermain
- Tampilan yang optimal untuk berbagai ukuran layar

### � Sistem Randomisasi Level
- **Level 1**: Labirin tutorial tetap (tidak ada variasi)
- **Level 2**: 2 variasi labirin yang dipilih secara acak
  - Variasi A: Layout dengan jalur berliku
  - Variasi B: Layout dengan rintangan tersebar
- **Level 3**: 3 variasi labirin yang dipilih secara acak
  - Variasi A: Layout klasik sulit
  - Variasi B: Layout dengan blok terpusat
  - Variasi C: Layout extra challenging dengan jalur sempit

### � Progres Otomatis dengan Variasi
- Otomatis lanjut ke level berikutnya setelah menyelesaikan level
- Tampilan transisi antar level (2 detik) dengan info randomisasi
- Setiap kali restart atau main ulang, variasi level akan berbeda
- Pesan congratulations setelah menyelesaikan semua level

### � Replay Value Tinggi
- **Replayability**: Setiap playthrough memberikan pengalaman berbeda dengan opsi restart dengan tombol R
- **Variasi Acak**: Level 2 dan 3 selalu memberikan tantangan baru
- **Tidak Monoton**: Pemain tidak akan bosan dengan layout yang sama

###  � Sistem Achievement
- **🏆 MASTER NAVIGATOR**: ≥3300 poin total
- **🥇 EXCELLENT PLAYER**: 2800-3299 poin
- **🥈 GOOD EFFORT**: 2000-2799 poin
- **🥉 KEEP PRACTICING**: <2000 poin

## Kontrol Game
- **↑ ↓ ← →**: Gerakkan ayam induk (setiap gerakan dihitung!)
- **R**: Restart game (reset scoring, kembali ke level 1)
- **X**: Tutup game

## Strategi Optimal

### 🧠 Tips Mencapai Skor Tinggi
1. **Pelajari Layout**: Observasi labirin sebelum bergerak
2. **Rencanakan Rute**: Cari jalur terpendek ke target
3. **Hindari Backtrack**: Jangan bergerak mundur kecuali terpaksa
4. **Gunakan Dinding**: Ikuti dinding untuk navigasi efisien
5. **Practice Mode**: Gunakan restart untuk mengasah strategi

## Struktur Level dengan Randomisasi
```
Level 1: Tutorial (Tetap)
├── Layout mudah yang konsisten untuk pembelajaran

Level 2: Sedang (2 Variasi Acak)
├── Variasi A: Jalur berliku dengan dinding tersebar
└── Variasi B: Layout dengan rintangan terpusat

Level 3: Sulit (3 Variasi Acak)
├── Variasi A: Layout klasik dengan jalur kompleks
├── Variasi B: Blok dinding terpusat dengan jalur sempit  
└── Variasi C: Extra challenging dengan rintangan maksimal
```

## Fitur Randomisasi Detail
- **Algoritma**: Menggunakan `random.randint()` untuk pemilihan variasi
- **Konsistensi**: Variasi dipilih saat memuat level, konsisten selama gameplay
- **Reset**: Setiap restart atau replay akan memilih variasi baru
- **Feedback**: Tampilan console menunjukkan variasi yang dipilih
- **UI Indicator**: Tampilan variasi di layar untuk referensi pemain

## Asset yang Digunakan
- `ayam_induk.png`: Karakter pemain
- `anak_ayam.png`: Target/tujuan
- `dinding.png`: Texture dinding labirin

## Cara Bermain
1. Jalankan `Main.py`
2. Selesaikan Level 1 (tutorial tetap)
3. Nikmati variasi acak di Level 2 dan 3
4. Setiap restart memberikan pengalaman berbeda
5. Gunakan tombol panah untuk navigasi
6. Tekan R untuk bermain lagi dengan variasi baru

## Teknologi
- Python 3.13+
- Pygame 2.6+
- Random module untuk sistem variasi
- Windows PowerShell compatible

## Tips Bermain
- 🧠 **Ingat Layout**: Setiap variasi memiliki strategi optimal berbeda
- 🔄 **Eksplorasi**: Coba restart untuk mengalami semua variasi
- 🎯 **Tantangan**: Level 3 Variasi C adalah yang paling sulit!

Selamat bermain dan nikmati pengalaman yang selalu berbeda! 🐔✨🎲
