from book import book
from datetime import datetime


class library(book):
    def __init__(self, nama_cabang="Pusat"):
        super().__init__(item_id=None, judul=None, penulis=None)
        self.nama_cabang = nama_cabang

    def show_catalog(self, katalog: dict):
        print(f"\n=== KATALOG PERPUSTAKAAN CABANG: {self.nama_cabang.upper()} ===")
        print(f"{'ID':<5} | {'JUDUL BUKU':<30} | {'PENULIS':<25} | {'STATUS'}")
        print("-" * 85)

        for id_buku, data in katalog.items():
            buku_obj = data['item']
            status_str = "[Tersedia]" if data['tersedia'] else "[Dipinjam]"
            print(f"{id_buku:<5} | {buku_obj.get_judul():<30} | {buku_obj.get_penulis():<25} | {status_str}")
        print("-" * 85)

    def peminjaman(self, katalog: dict, item_id: str):
        if item_id in katalog:
            if katalog[item_id]['tersedia']:
                katalog[item_id]['tersedia'] = False
                katalog[item_id]['item'].set_status(False)
                print(f"[SUKSES] Berhasil meminjam: {katalog[item_id]['item'].get_judul()}")
                return True
            else:
                print(f"[GAGAL] Buku '{katalog[item_id]['item'].get_judul()}' sedang dipinjam.")
        else:
            print(f"[GAGAL] Buku dengan ID '{item_id}' tidak ditemukan.")
        return False

    def pengembalian(self, katalog: dict, item_id: str, tgl_pinjam: str, tgl_kembali: str):
        if item_id not in katalog:
            print(f"[GAGAL] Buku dengan ID '{item_id}' tidak ditemukan.")
            return False
        if katalog[item_id]['tersedia']:
            print(f"[GAGAL] BUKU '{katalog[item_id]['item'].get_judul()}' sudah tersedia di perpustakaan.")
            return False

        d1 = datetime.strptime(tgl_pinjam, "%Y-%m-%d")
        d2 = datetime.strptime(tgl_kembali, "%Y-%m-%d")
        durasi = (d2 - d1).days
        batas_pinjam = 7
        hari_terlambat = max(0, durasi - batas_pinjam)
        denda = katalog[item_id]['item'].hitung_denda(hari_terlambat)
        katalog[item_id]['tersedia'] = True
        katalog[item_id]['item'].set_status(True)

        print(f"[SUKSES] Pengembalian: {katalog[item_id]['item'].get_judul()}")
        print(f"Total Durasi: {durasi} hari (Batas: {batas_pinjam} hari)")

        if denda > 0:
            print(f"Terlambat: {hari_terlambat} hari. TOTAL DENDA: Rp{denda:,}")
        else:
            print("Tidak ada denda. Terima kasih telah mengembalikan tepat waktu.")
        return True