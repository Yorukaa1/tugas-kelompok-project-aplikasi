# 🧩 Game Tebak Kata

## Pendahuluan

Game Tebak Kata adalah permainan sederhana berbasis Python yang meminta pemain menyusun huruf acak menjadi kata yang benar. Program dapat dimainkan melalui **tampilan jendela (GUI)** atau **terminal**.

Fungsi program adalah melatih kosakata dan ketelitian pemain dalam bentuk permainan. Setiap permainan berisi 5 soal. Pemain memilih satu dari empat tingkat kesulitan, lalu mengumpulkan skor dari setiap jawaban yang benar. Proyek ini dibuat secara berkelompok sebagai latihan kolaborasi menggunakan Git dan GitHub (branching, pull request, dan penyelesaian konflik).

## Fitur Utama

- Empat tingkat kesulitan: Easy, Medium, Hard, dan Very Hard
- Soal dan susunan huruf diacak
- Petunjuk pada level Easy, Medium, dan Hard
- Skor bertambah untuk setiap jawaban benar
- Pilihan untuk bermain lagi
- Dua versi tampilan: GUI dan terminal
- Fitur tambahan pada GUI:
  - Warna berbeda untuk tiap level
  - Huruf acak ditampilkan dalam kotak
  - Kesempatan berbentuk hati
  - Bar progres soal
  - Layar hasil permainan

### Tingkat Kesulitan

| Level     | Kesempatan per Soal | Poin per Soal | Skor Maksimal | Petunjuk  |
| --------- | ------------------- | ------------- | ------------- | --------- |
| Easy      | 5                   | 10            | 50            | Ada       |
| Medium    | 4                   | 20            | 100           | Ada       |
| Hard      | 3                   | 30            | 150           | Ada       |
| Very Hard | 2                   | 50            | 250           | Tidak ada |

## Panduan Instalasi

**Kebutuhan:**

- Python 3 (sudah termasuk Tkinter pada instalasi standar; Tkinter dipakai untuk versi GUI)
- Git

Program tidak memerlukan library tambahan, jadi tidak ada perintah `pip install`.

**Langkah instalasi:**

1. Buka terminal.
2. Salin (clone) repositori:

   ```
   git clone https://github.com/Yorukaa1/tugas-kelompok-project-aplikasi.git
   ```

3. Masuk ke folder proyek:

   ```
   cd tugas-kelompok-project-aplikasi
   ```

## Panduan Menjalankan

### Versi GUI

```
python gui.py
```

1. Klik tingkat kesulitan.
2. Susun huruf acak, lalu ketik jawaban.
3. Tekan **Enter** atau klik **Jawab**.
4. Klik **Lanjut** untuk ke soal berikutnya, atau **Lihat Hasil** pada soal terakhir.
5. Klik **Menu** untuk menghentikan permainan.

### Versi Terminal

```
python menu.py
```

1. Pilih level 1-4, atau 0 untuk keluar.
2. Ketik jawaban, lalu tekan Enter. Ketik `keluar` saat menjawab untuk menghentikan permainan.
3. Pilih `y` untuk main lagi atau `n` untuk selesai.
