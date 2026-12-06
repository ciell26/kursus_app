from abc import ABC, abstractmethod

from inti import InputTidakValidError, KuotaPenuhError, SerializableMixin


class Kelas(ABC, SerializableMixin):
    JENIS = ""   # diisi subclass
    FIELDS = ("id", "jenis", "nama", "tarif", "kuota_maks", "kuota_tersisa")

    def __init__(self, id, nama, tarif, kuota_maks, kuota_tersisa=None):
        nama = Kelas.nama_valid(nama)
        tarif = Kelas.angka_positif(tarif, "Tarif")
        kuota_maks = Kelas.angka_positif(kuota_maks, "Kuota")
        if kuota_tersisa is None:
            kuota_tersisa = kuota_maks   # kelas baru: kuota masih penuh
        if kuota_tersisa < 0 or kuota_tersisa > kuota_maks:
            raise InputTidakValidError("Kuota tersisa harus di antara 0 dan kuota maksimal.")

        self.__id = id
        self.__nama = nama
        self.__tarif = tarif
        self.__kuota_maks = kuota_maks
        self.__kuota_tersisa = kuota_tersisa

    @property
    def id(self):
        return self.__id

    @property
    def jenis(self):
        return self.JENIS

    @property
    def nama(self):
        return self.__nama

    @property
    def tarif(self):
        return self.__tarif

    @property
    def kuota_maks(self):
        return self.__kuota_maks

    @property
    def kuota_tersisa(self):
        return self.__kuota_tersisa

    def ada_kuota(self):
        return self.__kuota_tersisa > 0

    def kurangi_kuota(self):
        if not self.ada_kuota():
            raise KuotaPenuhError(f"Kuota kelas {self.nama} sudah penuh.")
        self.__kuota_tersisa -= 1

    def tambah_kuota(self):
        if self.__kuota_tersisa < self.__kuota_maks:
            self.__kuota_tersisa += 1

    def ubah(self, nama, tarif, kuota_maks):
        # semua divalidasi dulu, baru diubah
        nama = Kelas.nama_valid(nama)
        tarif = Kelas.angka_positif(tarif, "Tarif")
        kuota_maks = Kelas.angka_positif(kuota_maks, "Kuota")
        terisi = self.__kuota_maks - self.__kuota_tersisa
        if kuota_maks < terisi:                      # AB11
            raise InputTidakValidError(f"Kuota tidak boleh kurang dari kursi terisi ({terisi}).")
        self.__nama = nama
        self.__tarif = tarif
        self.__kuota_maks = kuota_maks
        self.__kuota_tersisa = kuota_maks - terisi

    @abstractmethod
    def hitung_biaya(self):
        pass

    def info(self):  # template method
        biaya = self.hitung_biaya()   # versi subclass yang dijalankan
        return (f"{self.id} | {self.nama} ({self.jenis}) | Rp{biaya:,} | "
                f"kuota {self.kuota_tersisa}/{self.kuota_maks}")

    def __str__(self):
        return self.info()

    @staticmethod
    def nama_valid(nama):
        nama = str(nama).strip()
        if not nama:
            raise InputTidakValidError("Nama kelas tidak boleh kosong.")
        return nama

    @staticmethod
    def angka_positif(nilai, label):
        try:
            angka = int(nilai)
        except ValueError:
            raise InputTidakValidError(f"{label} harus berupa angka bulat.")
        if angka <= 0:
            raise InputTidakValidError(f"{label} harus lebih dari 0.")
        return angka