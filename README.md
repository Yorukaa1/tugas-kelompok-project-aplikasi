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
## Dokumentasi Teknis

### Struktur File

| File           | Fungsi                                            |
| -------------- | ------------------------------------------------- |
| `gui.py`       | Program versi GUI                                 |
| `menu.py`      | Program utama versi terminal                      |
| `level.py`     | Menu tingkat kesulitan versi terminal             |
| `permainan.py` | Alur permainan versi terminal dan pengacakan kata |
| `kata.py`      | Daftar kata, petunjuk, dan pengaturan level       |

### Flowchart Alur Permainan

```mermaid
flowchart TD
    A([Mulai]) --> B["Pilih tingkat kesulitan<br/>Easy / Medium / Hard / Very Hard"]
    B --> C{"Keluar?<br/>pilih 0 di terminal"}
    C -- Ya --> Z([Selesai])
    C -- Tidak --> D["Ambil 5 soal dari kata.py<br/>dan acak susunan huruf"]
    D --> E["Tampilkan huruf acak<br/>dan petunjuk, kecuali Very Hard"]
    E --> F[Pemain mengetik jawaban]
    F --> G{"Ketik keluar<br/>atau klik Menu?"}
    G -- Ya --> Z
    G -- Tidak --> H{Jawaban benar?}
    H -- Ya --> I[Skor bertambah sesuai level]
    H -- Tidak --> J[Kesempatan berkurang]
    J --> K{Kesempatan masih ada?}
    K -- Ya --> F
    K -- Tidak --> L
    I --> L{Masih ada soal berikutnya?}
    L -- Ya --> E
    L -- Tidak --> M[Tampilkan skor akhir]
    M --> N{Main lagi?}
    N -- Ya --> B
    N -- Tidak --> Z
```
### Penjelasan Flowchart

1. **Pilih tingkat kesulitan.** Pemain memilih Easy, Medium, Hard, atau Very Hard. Level menentukan jumlah kesempatan, poin per soal, dan ada tidaknya petunjuk (data level ada di `kata.py`). Di terminal, pemain juga bisa memilih 0 untuk keluar.
2. **Siapkan soal.** Program mengambil 5 kata dari `kata.py`, lalu mengacak urutan huruf setiap kata (`permainan.py`).
3. **Tampilkan soal.** Huruf acak ditampilkan. Petunjuk ditampilkan pada level Easy, Medium, dan Hard, tetapi tidak pada Very Hard.
4. **Pemain menjawab.** Pemain mengetik jawaban. Pemain dapat menghentikan permainan kapan saja dengan mengetik `keluar` (terminal) atau klik **Menu** (GUI).
5. **Periksa jawaban.** Jika benar, skor bertambah sesuai poin level. Jika salah, kesempatan berkurang dan pemain boleh mencoba lagi selama kesempatan masih ada.
6. **Soal berikutnya.** Setelah soal selesai (dijawab benar atau kesempatan habis), program lanjut ke soal berikutnya sampai ke-5 soal selesai.
7. **Hasil dan main lagi.** Setelah soal ke-5, program menampilkan skor akhir. Pemain memilih main lagi (kembali ke pilih level) atau selesai.

## Daftar Kontributor

| No | Nama Lengkap                  | NIM          | GitHub                                                                   | Keterangan                          |
| -- | ----------------------------- | ------------ | ------------------------------------------------------------------------ | ----------------------------------- |
| 1  | Louis Febrian Samuel Malado   | 260211060075 | [Yorukaa1](https://github.com/Yorukaa1)                                  | Project Maintainer; membuat menu    |
| 2  | Michael Rotua Silalahi        | 260211060038 | [michaelrotuasilalahi](https://github.com/michaelrotuasilalahi)          | Contributor; daftar kata dan GUI    |
| 3  | Christo Evan Renata Bawekes   | 260211060021 | [stonneweallchristto-wq](https://github.com/stonneweallchristto-wq)      | Contributor; fitur permainan        |
| 4  | Alexander Christiano Lumatauw | 260211060002 | [alexanderlumatauw-droid](https://github.com/alexanderlumatauw-droid)    | Contributor; fitur level            |
