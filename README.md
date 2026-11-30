# 🧩 Game Tebak Kata

Game Tebak Kata adalah permainan sederhana berbasis Python yang meminta pemain menyusun huruf acak menjadi kata yang benar. Game dapat dimainkan melalui **tampilan jendela (GUI)** atau **terminal**. Setiap permainan berisi 5 soal.

## ✨ Fitur

- Empat tingkat kesulitan
- Soal dan susunan huruf diacak
- Petunjuk di level Easy, Medium, dan Hard
- Skor bertambah untuk setiap jawaban benar
- Pilihan main lagi
- Tampilan GUI dengan:
  - Warna berbeda untuk tiap level
  - Huruf acak dalam kotak
  - Kesempatan berbentuk hati
  - Bar progres soal
  - Layar hasil permainan

## 🎯 Tingkat Kesulitan

| Level | Kesempatan per Soal | Poin per Soal | Skor Maksimal | Petunjuk |
|---|---|---|---|---|
| Easy | 5 | 10 | 50 | Ada |
| Medium | 4 | 20 | 100 | Ada |
| Hard | 3 | 30 | 150 | Ada |
| Very Hard | 2 | 50 | 250 | Tidak ada |

## 🚀 Cara Menjalankan

Pastikan Python dan Git sudah terpasang. Buka terminal, lalu jalankan:

```
git clone https://github.com/Yorukaa1/tugas-kelompok-project-aplikasi.git
cd tugas-kelompok-project-aplikasi
```

### Versi GUI

```
python gui.py
```

1. Klik tingkat kesulitan.
2. Susun huruf acak, lalu ketik jawaban.
3. Tekan **Enter** atau klik **Jawab**.
4. Klik **Lanjut** untuk ke soal berikutnya, atau **Lihat Hasil** pada soal terakhir.
5. Klik **Menu** untuk menghentikan permainan.

Versi GUI memakai Tkinter, yaitu modul tampilan Python.

### Versi Terminal

```
python menu.py
```

1. Pilih level 1-4, atau 0 untuk keluar.
2. Ketik jawaban, lalu tekan Enter. Ketik `keluar` saat menjawab untuk menghentikan permainan.
3. Pilih `y` untuk main lagi atau `n` untuk selesai.

## 📁 Struktur File

| File | Fungsi |
|---|---|
| `gui.py` | Program versi GUI |
| `menu.py` | Program utama versi terminal |
| `level.py` | Menu tingkat kesulitan versi terminal |
| `permainan.py` | Alur permainan versi terminal dan pengacakan kata |
| `kata.py` | Daftar kata, petunjuk, dan pengaturan level |
