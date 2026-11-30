# Game Tebak Kata

Program Tebak Kata adalah permainan yang meminta pemain menyusun huruf acak menjadi kata yang benar. Program dapat dimainkan melalui terminal atau tampilan jendela (GUI). Setiap permainan berisi 5 soal.

## Tingkat Kesulitan

| Level | Kesempatan per Soal | Poin per Soal | Petunjuk |
|---|---|---|---|
| Easy | 5 | 10 | Ada |
| Medium | 4 | 20 | Ada |
| Hard | 3 | 30 | Ada |
| Very Hard | 2 | 50 | Tidak ada |

## Cara Menjalankan

Pastikan Python dan Git sudah terpasang. Buka terminal, lalu jalankan:

```
git clone https://github.com/Yorukaa1/tugas-kelompok-project-aplikasi.git
cd tugas-kelompok-project-aplikasi
```

### Versi Terminal

```
python menu.py
```

1. Pilih level 1-4, atau 0 untuk keluar.
2. Ketik jawaban, lalu tekan Enter. Ketik `keluar` saat menjawab untuk menghentikan permainan.
3. Pilih `y` untuk main lagi atau `n` untuk selesai.

### Versi Tampilan Jendela (GUI)

```
python gui.py
```

1. Klik tombol tingkat kesulitan.
2. Ketik jawaban, lalu tekan Enter atau klik **Jawab**.
3. Klik **Lanjut** untuk melanjutkan.
4. Klik **Kembali ke Menu** untuk menghentikan permainan.

Versi GUI memakai Tkinter, yaitu modul tampilan Python.

## Struktur File

| File | Fungsi |
|---|---|
| `menu.py` | Program utama versi terminal |
| `gui.py` | Program versi tampilan jendela |
| `level.py` | Menu tingkat kesulitan versi terminal |
| `permainan.py` | Alur permainan, skor, dan pengacakan kata |
| `kata.py` | Daftar kata, petunjuk, dan pengaturan level |
