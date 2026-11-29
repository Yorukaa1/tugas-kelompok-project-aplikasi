import random

JUMLAH_SOAL = 5


def acak_kata(kata):
    """Mengacak huruf sampai hasilnya berbeda dari kata asli."""
    huruf = list(kata)
    hasil = kata
    while hasil == kata:
        random.shuffle(huruf)
        hasil = "".join(huruf)
    return hasil


def main_game(level):
    """Menjalankan satu permainan sesuai level yang dipilih."""
    print(f"\nLevel {level['nama']}: {JUMLAH_SOAL} soal.")
    print("Ketik 'keluar' untuk berhenti.")

    skor = 0
    soal = random.sample(level["kata"], JUMLAH_SOAL)

    for nomor, (kata, petunjuk) in enumerate(soal, start=1):
        print(f"\nSoal {nomor}")
        print(f"Kata acak : {acak_kata(kata).upper()}")
        if level["petunjuk"]:
            print(f"Petunjuk  : {petunjuk}")

        sisa = level["kesempatan"]
        while sisa > 0:
            jawaban = input("Jawabanmu : ").strip().lower()

            if jawaban == "keluar":
                print(f"\nPermainan dihentikan. Skor kamu: {skor}")
                return

            if jawaban == "":
                print("Jawaban tidak boleh kosong.")
                continue

            if jawaban == kata:
                skor += level["poin"]
                print(f"Benar! +{level['poin']} poin (Total: {skor})")
                break

            sisa -= 1
            if sisa > 0:
                print(f"Salah. Sisa kesempatan: {sisa}")
            else:
                print(f"Kesempatan habis. Jawabannya: {kata.upper()}")

    print(f"\nPermainan selesai. Skor akhir: {skor} dari "
          f"{JUMLAH_SOAL * level['poin']}")
