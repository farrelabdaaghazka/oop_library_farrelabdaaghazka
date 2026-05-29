class book:
    denda_per_hari = 2000

    def __init__(self, item_id=None, judul=None, penulis=None):
        self.__item_id = item_id
        self.__judul = judul
        self.__penulis = penulis
        self.__status = True

    def get_item_id(self):
        return self.__item_id

    def get_judul(self):
        return self.__judul

    def get_penulis(self):
        return self.__penulis

    def get_status(self):
        return self.__status

    def set_item_id(self, item_id: str):
        self.__item_id = item_id

    def set_judul(self, judul: str):
        self.__judul = judul

    def set_penulis(self, penulis: str):
        self.__penulis = penulis

    def set_status(self, status: bool):
        self.__status = status

    def hitung_denda(self, hari_terlambat: int):
        if hari_terlambat > 0:
            return hari_terlambat * self.denda_per_hari
        return 0