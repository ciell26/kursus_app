from entitas.kelas.kelas import Kelas


class KelasReguler(Kelas):
    JENIS = "reguler"

    def hitung_biaya(self):
        return self.tarif