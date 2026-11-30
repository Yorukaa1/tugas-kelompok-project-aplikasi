"""Tampilan jendela untuk Game Tebak Kata (memakai kata.py dan permainan.py)."""
import random
import tkinter as tk

from kata import LEVEL
from permainan import JUMLAH_SOAL, acak_kata

LATAR = "#0f172a"
KARTU = "#1e293b"
TEKS = "#f8fafc"
REDUP = "#94a3b8"
KUNING = "#facc15"
HIJAU = "#4ade80"
MERAH = "#f87171"
BIRU = "#38bdf8"
ABU = "#475569"
WARNA_LEVEL = {"Easy": HIJAU, "Medium": BIRU, "Hard": "#fb923c",
               "Very Hard": MERAH}
HURUF = "Segoe UI"


def terangkan(warna):
    """Membuat warna sedikit lebih terang untuk efek saat disorot."""
    angka = [int(warna[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{n + (255 - n) // 4:02x}" for n in angka)


class TebakKata:
    def __init__(self, root):
        self.root = root
        root.title("Game Tebak Kata")
        root.geometry("660x620")
        root.minsize(660, 620)
        root.configure(bg=LATAR)
        self.frame = None
        self.tampil_menu()

    # ---------- komponen dasar ----------
    def layar_baru(self):
        if self.frame:
            self.frame.destroy()
        self.frame = tk.Frame(self.root, bg=LATAR)
        self.frame.pack(expand=True, fill="both", padx=24, pady=16)

    def label(self, teks, ukuran=12, tebal=False, warna=TEKS,
              induk=None, jarak=4):
        induk = induk or self.frame
        gaya = (HURUF, ukuran, "bold" if tebal else "normal")
        widget = tk.Label(induk, text=teks, font=gaya, fg=warna,
                          bg=induk["bg"], wraplength=560)
        widget.pack(pady=jarak)
        return widget

    def tombol(self, teks, aksi, warna, induk=None, lebar=26, teks_warna=LATAR):
        widget = tk.Button(induk or self.frame, text=teks, command=aksi,
                           font=(HURUF, 12, "bold"), width=lebar, pady=6,
                           bg=warna, fg=teks_warna,
                           activebackground=terangkan(warna),
                           activeforeground=teks_warna,
                           relief="flat", bd=0, cursor="hand2")
        widget.bind("<Enter>", lambda e: widget.config(bg=terangkan(warna)))
        widget.bind("<Leave>", lambda e: widget.config(bg=warna))
        widget.bind("<Return>", lambda e: widget.invoke())
        return widget

    def ubin_huruf(self, kata, induk):
        """Menggambar setiap huruf di dalam kotak."""
        lebar_area = 560
        jarak = 4
        sisi = min(54, (lebar_area - jarak * (len(kata) - 1)) // len(kata))
        kanvas = tk.Canvas(induk, width=lebar_area, height=60,
                           bg=induk["bg"], highlightthickness=0)
        kanvas.pack(pady=8)
        x = (lebar_area - (sisi * len(kata) + jarak * (len(kata) - 1))) // 2
        for huruf in kata:
            kanvas.create_rectangle(x, 6, x + sisi, 56, fill=KUNING, width=0)
            kanvas.create_text(x + sisi // 2, 31, text=huruf, fill=LATAR,
                               font=(HURUF, max(12, sisi // 3 + 3), "bold"))
            x += sisi + jarak

    def bar_progres(self, selesai, warna):
        kanvas = tk.Canvas(self.frame, width=560, height=10, bg=ABU,
                           highlightthickness=0)
        kanvas.pack(pady=8)
        kanvas.create_rectangle(0, 0, 560 * selesai // JUMLAH_SOAL, 10,
                                fill=warna, width=0)

    # ---------- layar ----------
    def tampil_menu(self):
        self.layar_baru()
        self.label("🧩", 36, jarak=0)
        self.label("TEBAK KATA", 30, True, KUNING, jarak=0)
        self.label("Susun huruf acak menjadi kata yang benar", 12,
                   warna=REDUP)
        self.label("Pilih tingkat kesulitan", 13, True, jarak=10)
        for level in LEVEL.values():
            nama = level["nama"]
            teks = (f"{nama}  •  {level['kesempatan']} nyawa  •  "
                    f"{level['poin']} poin")
            self.tombol(teks, lambda l=level: self.mulai(l),
                        WARNA_LEVEL.get(nama, BIRU), lebar=34).pack(pady=5)
        self.tombol("Keluar", self.root.destroy, ABU, lebar=16,
                    teks_warna=TEKS).pack(pady=14)

    def mulai(self, level):
        self.level = level
        self.soal = random.sample(level["kata"], JUMLAH_SOAL)
        self.nomor = 0
        self.skor = 0
        self.tampil_soal()

    def teks_nyawa(self):
        hilang = self.level["kesempatan"] - self.sisa
        return "♥ " * self.sisa + "♡ " * hilang

    def tampil_soal(self):
        self.layar_baru()
        self.kata, petunjuk = self.soal[self.nomor]
        self.sisa = self.level["kesempatan"]
        warna = WARNA_LEVEL.get(self.level["nama"], BIRU)

        atas = tk.Frame(self.frame, bg=LATAR)
        atas.pack(fill="x", padx=26)
        tk.Label(atas, text=f"{self.level['nama'].upper()}  |  "
                 f"Soal {self.nomor + 1}/{JUMLAH_SOAL}",
                 font=(HURUF, 12, "bold"), fg=warna, bg=LATAR).pack(side="left")
        self.label_skor = tk.Label(atas, text=f"⭐ Skor: {self.skor}",
                                   font=(HURUF, 13, "bold"), fg=KUNING,
                                   bg=LATAR)
        self.label_skor.pack(side="right")
        self.bar_progres(self.nomor, warna)

        kartu = tk.Frame(self.frame, bg=KARTU, padx=10, pady=10)
        kartu.pack(fill="x", pady=6)
        self.label("Huruf acak", 11, warna=REDUP, induk=kartu)
        self.ubin_huruf(acak_kata(self.kata).upper(), kartu)
        if self.level["petunjuk"]:
            self.label(f"💡 {petunjuk}", 12, induk=kartu)
        else:
            self.label("🔒 Tanpa petunjuk", 12, warna=REDUP, induk=kartu)

        self.label_sisa = self.label(self.teks_nyawa(), 20, warna=MERAH)

        self.isian = tk.Entry(self.frame, font=(HURUF, 18), justify="center",
                              width=24, bg=TEKS, fg=LATAR,
                              insertbackground=LATAR, relief="flat",
                              highlightthickness=3, highlightbackground=ABU,
                              highlightcolor=BIRU, disabledbackground=ABU,
                              disabledforeground=TEKS)
        self.isian.pack(pady=6, ipady=5)
        self.isian.focus()
        self.isian.bind("<Return>", lambda e: self.cek_jawaban())

        self.pesan = self.label("", 12, True)

        baris = tk.Frame(self.frame, bg=LATAR)
        baris.pack(pady=6)
        self.tombol("☰ Menu", self.tampil_menu, ABU, baris, 12,
                    TEKS).pack(side="left", padx=6)
        self.tombol_aksi = self.tombol("Jawab ➜", self.cek_jawaban, BIRU,
                                       baris, 18)
        self.tombol_aksi.pack(side="left", padx=6)

    def cek_jawaban(self):
        jawaban = self.isian.get().strip().lower()
        if jawaban == "":
            self.pesan.config(text="Jawaban tidak boleh kosong.", fg=KUNING)
            return

        if jawaban == self.kata:
            self.skor += self.level["poin"]
            self.label_skor.config(text=f"⭐ Skor: {self.skor}")
            self.selesai_soal(f"✔ Benar! +{self.level['poin']} poin", HIJAU)
            return

        self.sisa -= 1
        self.label_sisa.config(text=self.teks_nyawa())
        self.isian.delete(0, tk.END)
        if self.sisa > 0:
            self.pesan.config(text="✘ Salah, coba lagi.", fg=MERAH)
        else:
            self.selesai_soal(f"Nyawa habis. Jawabannya: "
                              f"{self.kata.upper()}", MERAH)

    def selesai_soal(self, teks, warna):
        self.pesan.config(text=teks, fg=warna)
        self.isian.config(state="disabled")
        akhir = self.nomor + 1 == JUMLAH_SOAL
        self.tombol_aksi.config(text="Lihat Hasil ➜" if akhir else "Lanjut ➜",
                                command=self.lanjut)
        self.tombol_aksi.focus()

    def lanjut(self):
        self.nomor += 1
        if self.nomor < JUMLAH_SOAL:
            self.tampil_soal()
        else:
            self.tampil_hasil()

    def tampil_hasil(self):
        self.layar_baru()
        maksimal = JUMLAH_SOAL * self.level["poin"]
        benar = self.skor // self.level["poin"]
        if benar == JUMLAH_SOAL:
            ikon, komentar = "🏆", "Sempurna!"
        elif benar >= 3:
            ikon, komentar = "🎉", "Hebat!"
        else:
            ikon, komentar = "💪", "Ayo coba lagi!"

        self.label(ikon, 54, jarak=10)
        self.label(komentar, 26, True, KUNING)
        kartu = tk.Frame(self.frame, bg=KARTU, padx=20, pady=14)
        kartu.pack(fill="x", padx=60, pady=14)
        self.label("Skor akhir", 12, warna=REDUP, induk=kartu)
        self.label(f"{self.skor} / {maksimal}", 32, True, induk=kartu)
        self.label(f"{benar} dari {JUMLAH_SOAL} soal benar  •  "
                   f"Level {self.level['nama']}", 12, induk=kartu)
        self.tombol("↻ Main Lagi", self.tampil_menu, HIJAU).pack(pady=6)
        self.tombol("Keluar", self.root.destroy, ABU,
                    teks_warna=TEKS).pack(pady=6)


if __name__ == "__main__":
    jendela = tk.Tk()
    TebakKata(jendela)
    jendela.mainloop()
