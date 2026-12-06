from abc import ABC, abstractmethod


class MetodePembayaran(ABC):  # interface: isinya hanya method abstrak
    NAMA = ""

    @abstractmethod
    def hitung_biaya_admin(self, biaya_kelas):
        pass


class Tunai(MetodePembayaran):
    NAMA = "tunai"

    def hitung_biaya_admin(self, biaya_kelas):
        return 0


class Transfer(MetodePembayaran):
    NAMA = "transfer"

    def hitung_biaya_admin(self, biaya_kelas):
        return 2500


class EWallet(MetodePembayaran):
    NAMA = "ewallet"

    def hitung_biaya_admin(self, biaya_kelas):
        return biaya_kelas * 2 // 100   # 2% dari biaya kelas