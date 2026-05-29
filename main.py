from book import book
from library import library

perpus = library("Omah Library")

katalog_perpustakaan = {
    "B01": {"item": book("B01", "The Alchemist", "Paulo Coelho"), "tersedia": True},
    "B02": {"item": book("B02", "Eleven Minutes", "Paulo Coelho"), "tersedia": True},
    "B03": {"item": book("B03", "The Prince", "Niccolo Machiavelli"), "tersedia": True},
    "B04": {"item": book("B04", "The Art of War (Adapt.)", "Niccolo Machiavelli"), "tersedia": True},
    "B05": {"item": book("B05", "Leviathan", "Thomas Hobbes"), "tersedia": True},
    "B06": {"item": book("B06", "Masnavi", "Jalaludin Rumi"), "tersedia": True},
    "B07": {"item": book("B07", "Fihi Ma Fihi", "Jalaludin Rumi"), "tersedia": True},
    "B08": {"item": book("B08", "The Divan-e Shams", "Jalaludin Rumi"), "tersedia": True},
    "B09": {"item": book("B09", "Veronika Decides to Die", "Paulo Coelho"), "tersedia": True},
    "B10": {"item": book("B10", "Discourses on Livy", "Niccolo Machiavelli"), "tersedia": True},
}

def main():
    while True:
        print("\n" + "=" * 15 + " MENU PERPUSTAKAAN " + "=" * 15)
        print("1. Tampilkan daftar buku")
        print("2. Pinjam buku")
        print("3. Kembalikan buku")
        print("4. Exit")

        pilihan = input("Pilihan menu (1-4): ")

        if pilihan == '1':
            perpus.show_catalog(katalog_perpustakaan)
        elif pilihan == '2':
            id_buku = input("Masukkan ID Buku yang ingin dipinjam: ").upper()
            perpus.peminjaman(katalog_perpustakaan, id_buku)
        elif pilihan == '3':
            id_buku = input("Masukkan ID Buku untuk DIKEMBALIKAN: ").upper()
            print("Masukkan tanggal dengan format YYYY-MM-DD")
            tgl_p = input("Tanggal Pinjam: ")
            tgl_k = input("Tanggal Kembali: ")
            perpus.pengembalian(katalog_perpustakaan, id_buku, tgl_p, tgl_k)
        elif pilihan == '4':
            print("Terima kasih sudah menggunakan layanan perpustakaan ini!")
            break
        else:
            print("[ERROR] Pilihan tidak valid!")

if __name__ == "__main__":
    main()