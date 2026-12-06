from entitas.kelas.kelas import Kelas


class KelasOnline(Kelas):
    JENIS = "online"

    def hitung_biaya(self):
        return self.tarif * 90 // 100   # potongan 10%