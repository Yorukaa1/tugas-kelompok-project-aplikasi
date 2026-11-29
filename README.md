# Game Tebak Kata

Program Tebak Kata adalah permainan berbasis terminal yang meminta pemain menyusun huruf acak menjadi kata yang benar. Setiap permainan berisi 5 soal, dan pemain dapat bermain lagi setelah menyelesaikannya.

## Tingkat Kesulitan

| Level | Kesempatan per Soal | Poin per Soal | Petunjuk |
|---|---|---|---|
| Easy | 5 | 10 | Ada |
| Medium | 4 | 20 | Ada |
| Hard | 3 | 30 | Ada |
| Very Hard | 2 | 50 | Tidak ada |

## Cara Menjalankan

1. Pastikan Python dan Git sudah terpasang.
2. Buka terminal, lalu jalankan:

```
git clone https://github.com/Yorukaa1/tugas-kelompok-project-aplikasi.git
cd tugas-kelompok-project-aplikasi
python menu.py
```

3. Pilih level 1-4, atau 0 untuk keluar.
4. Ketik jawaban, lalu tekan Enter. Ketik `keluar` saat menjawab untuk menghentikan permainan.

## Struktur File

| File | Fungsi |
|---|---|
| `menu.py` | Program utama dan pilihan main lagi |
| `level.py` | Menu tingkat kesulitan |
| `permainan.py` | Alur permainan dan skor |
| `kata.py` | Daftar kata, petunjuk, dan pengaturan level |
