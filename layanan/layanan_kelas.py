from entitas import PabrikKelas


class LayananKelas:
    # tambah, ubah, dan lihat kelas

    def __init__(self, penyimpanan_kelas):
        self.__kelas = penyimpanan_kelas

    def tambah(self, jenis, nama, tarif, kuota):
        kelas = PabrikKelas.buat(jenis, self.__kelas.id_berikutnya(), nama, tarif, kuota)
        self.__kelas.tambah(kelas)
        return kelas

    def ambil(self, kelas_id):
        return self.__kelas.ambil(kelas_id)

    def ubah(self, kelas_id, nama, tarif, kuota):
        kelas = self.__kelas.ambil(kelas_id)     # AB1
        kelas.ubah(nama, tarif, kuota)           # AB11
        self.__kelas.perbarui(kelas)
        return kelas

    def semua(self):
        return self.__kelas.semua()