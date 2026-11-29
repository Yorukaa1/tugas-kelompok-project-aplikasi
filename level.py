from kata import LEVEL


def pilih_level():
    """Menampilkan menu dan mengembalikan data level, atau None jika keluar."""
    print("\nPilih tingkat kesulitan:")
    for nomor, level in LEVEL.items():
        info = "ada petunjuk" if level["petunjuk"] else "tanpa petunjuk"
        print(f"{nomor}. {level['nama']} ({level['kesempatan']} kesempatan, "
              f"{level['poin']} poin per soal, {info})")
    print("0. Keluar")

    while True:
        pilihan = input("Pilihanmu : ").strip()
        if pilihan == "0":
            return None
        if pilihan in LEVEL:
            return LEVEL[pilihan]
        print("Pilihan tidak valid. Masukkan angka 0-4.")
