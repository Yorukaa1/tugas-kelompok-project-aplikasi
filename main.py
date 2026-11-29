from level import pilih_level
from permainan import main_game


def main():
    print("=== GAME TEBAK KATA ===")

    while True:
        level = pilih_level()
        if level is None:
            break

        main_game(level)

        lagi = ""
        while lagi not in ("y", "n"):
            lagi = input("\nMain lagi? (y/n) : ").strip().lower()
        if lagi == "n":
            break

    print("Terima kasih sudah bermain!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPermainan dihentikan.")
