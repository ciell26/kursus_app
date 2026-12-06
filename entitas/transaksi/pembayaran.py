from inti import InputTidakValidError, SerializableMixin


class Pembayaran(SerializableMixin):
    FIELDS = ("id", "pendaftaran_id", "metode", "biaya_kelas", "biaya_admin")

    def __init__(self, id, pendaftaran_id, metode, biaya_kelas, biaya_admin):
        if biaya_kelas <= 0:
            raise InputTidakValidError("Biaya kelas harus lebih dari 0.")
        if biaya_admin < 0:
            raise InputTidakValidError("Biaya admin tidak boleh negatif.")
        self.__id = id
        self.__pendaftaran_id = pendaftaran_id
        self.__metode = metode
        self.__biaya_kelas = biaya_kelas
        self.__biaya_admin = biaya_admin

    @property
    def id(self):
        return self.__id

    @property
    def pendaftaran_id(self):
        return self.__pendaftaran_id

    @property
    def metode(self):
        return self.__metode

    @property
    def biaya_kelas(self):
        return self.__biaya_kelas

    @property
    def biaya_admin(self):
        return self.__biaya_admin

    @property
    def total(self):
        return self.__biaya_kelas + self.__biaya_admin

    def __str__(self):
        return (f"{self.id} | pendaftaran {self.pendaftaran_id} | {self.metode} | "
                f"total Rp{self.total:,}")