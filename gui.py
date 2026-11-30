"""Tampilan jendela untuk Game Tebak Kata (memakai kata.py dan permainan.py)."""
import random
import tkinter as tk

from kata import LEVEL
from permainan import JUMLAH_SOAL, acak_kata

LATAR = "#1e1e2e"
TEKS = "#ffffff"


class TebakKata:
    def __init__(self, root):
        self.root = root
        root.title("Game Tebak Kata")
        root.geometry("520x500")
        root.configure(bg=LATAR)
        self.frame = None
        self.tampil_menu()

    def layar_baru(self):
        if self.frame:
            self.frame.destroy()
        self.frame = tk.Frame(self.root, bg=LATAR)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

    def label(self, teks, ukuran=12, tebal=False, warna=TEKS):
        gaya = ("Arial", ukuran, "bold" if tebal else "normal")
        widget = tk.Label(self.frame, text=teks, font=gaya, fg=warna,
                          bg=LATAR, wraplength=460)
        widget.pack(pady=6)
        return widget

    def tombol(self, teks, aksi):
        widget = tk.Button(self.frame, text=teks, command=aksi,
                           font=("Arial", 12), width=24)
        widget.pack(pady=5)
        return widget

    def tampil_menu(self):
        self.layar_baru()
        self.label("GAME TEBAK KATA", 22, True)
        self.label("Pilih tingkat kesulitan")
        for level in LEVEL.values():
            self.tombol(level["nama"], lambda l=level: self.mulai(l))
        self.tombol("Keluar", self.root.destroy)

    def mulai(self, level):
        self.level = level
        self.soal = random.sample(level["kata"], JUMLAH_SOAL)
        self.nomor = 0
        self.skor = 0
        self.tampil_soal()

    def tampil_soal(self):
        self.layar_baru()
        self.kata, petunjuk = self.soal[self.nomor]
        self.sisa = self.level["kesempatan"]

        self.label(f"Level {self.level['nama']}  |  "
                   f"Soal {self.nomor + 1} dari {JUMLAH_SOAL}")
        self.label_skor = self.label(f"Skor: {self.skor}")
        self.label(acak_kata(self.kata).upper(), 24, True, "#f9e2af")
        if self.level["petunjuk"]:
            self.label(f"Petunjuk: {petunjuk}")
        self.label_sisa = self.label(f"Sisa kesempatan: {self.sisa}")

        self.isian = tk.Entry(self.frame, font=("Arial", 16), justify="center")
        self.isian.pack(pady=6)
        self.isian.focus()
        self.isian.bind("<Return>", lambda e: self.cek_jawaban())

        self.pesan = self.label("", 12, True)
        self.tombol_aksi = self.tombol("Jawab", self.cek_jawaban)
        self.tombol("Kembali ke Menu", self.tampil_menu)

    def cek_jawaban(self):
        jawaban = self.isian.get().strip().lower()
        if jawaban == "":
            self.pesan.config(text="Jawaban tidak boleh kosong.", fg="#f9e2af")
            return

        if jawaban == self.kata:
            self.skor += self.level["poin"]
            self.label_skor.config(text=f"Skor: {self.skor}")
            self.selesai_soal(f"Benar! +{self.level['poin']} poin", "#a6e3a1")
            return

        self.sisa -= 1
        self.label_sisa.config(text=f"Sisa kesempatan: {self.sisa}")
        self.isian.delete(0, tk.END)
        if self.sisa > 0:
            self.pesan.config(text="Salah, coba lagi.", fg="#f38ba8")
        else:
            self.selesai_soal(f"Kesempatan habis. Jawabannya: "
                              f"{self.kata.upper()}", "#f38ba8")

    def selesai_soal(self, teks, warna):
        self.pesan.config(text=teks, fg=warna)
        self.isian.config(state="disabled")
        self.tombol_aksi.config(text="Lanjut", command=self.lanjut)
        self.tombol_aksi.focus()
        self.tombol_aksi.bind("<Return>", lambda e: self.tombol_aksi.invoke())

    def lanjut(self):
        self.nomor += 1
        if self.nomor < JUMLAH_SOAL:
            self.tampil_soal()
        else:
            self.tampil_hasil()

    def tampil_hasil(self):
        self.layar_baru()
        self.label("Permainan Selesai", 22, True)
        self.label(f"Skor akhir: {self.skor} dari "
                   f"{JUMLAH_SOAL * self.level['poin']}", 16)
        self.tombol("Main Lagi", self.tampil_menu)
        self.tombol("Keluar", self.root.destroy)


if __name__ == "__main__":
    jendela = tk.Tk()
    TebakKata(jendela)
    jendela.mainloop()
