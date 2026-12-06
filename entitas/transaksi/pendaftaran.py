from inti import InputTidakValidError, SerializableMixin, StatusTidakValidError


class Pendaftaran(SerializableMixin):
    MENUNGGU = "MENUNGGU_PEMBAYARAN"
    LUNAS = "LUNAS"
    DIBATALKAN = "DIBATALKAN"
    FIELDS = ("id", "peserta_id", "kelas_id", "status")

    def __init__(self, id, peserta_id, kelas_id, status=MENUNGGU):
        if status not in (Pendaftaran.MENUNGGU, Pendaftaran.LUNAS, Pendaftaran.DIBATALKAN):
            raise InputTidakValidError(f"Status pendaftaran tidak dikenal: {status}")
        self.__id = id
        self.__peserta_id = peserta_id
        self.__kelas_id = kelas_id
        self.__status = status

    @property
    def id(self):
        return self.__id

    @property
    def peserta_id(self):
        return self.__peserta_id

    @property
    def kelas_id(self):
        return self.__kelas_id

    @property
    def status(self):
        return self.__status

    @property
    def aktif(self):
        return self.__status != Pendaftaran.DIBATALKAN

    def tandai_lunas(self):
        if self.__status != Pendaftaran.MENUNGGU:
            raise StatusTidakValidError(
                f"Pendaftaran {self.id} berstatus {self.status}, tidak bisa dibayar.")
        self.__status = Pendaftaran.LUNAS

    def batalkan(self):
        if self.__status != Pendaftaran.MENUNGGU:
            raise StatusTidakValidError(
                f"Pendaftaran {self.id} berstatus {self.status}, tidak bisa dibatalkan.")
        self.__status = Pendaftaran.DIBATALKAN

    def __str__(self):
        return f"{self.id} | peserta {self.peserta_id} | kelas {self.kelas_id} | {self.status}"