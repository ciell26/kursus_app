from entitas import Pendaftaran
from inti import AksesDitolakError, PendaftaranGandaError


class LayananPendaftaran:
    # proses pendaftaran dan pembatalan

    def __init__(self, penyimpanan_pendaftaran, penyimpanan_kelas):
        self.__pendaftaran = penyimpanan_pendaftaran
        self.__kelas = penyimpanan_kelas

    def daftar(self, peserta, kelas_id):
        kelas = self.__kelas.ambil(kelas_id)         # AB1
        for d in self.milik(peserta.id):             # AB2
            if d.kelas_id == kelas.id and d.aktif:
                raise PendaftaranGandaError(
                    f"{peserta.nama} sudah terdaftar di kelas {kelas.nama} ({d.id}).")
        kelas.kurangi_kuota()                        # AB3
        pendaftaran = Pendaftaran(self.__pendaftaran.id_berikutnya(), peserta.id, kelas.id)
        self.__pendaftaran.tambah(pendaftaran)
        self.__kelas.perbarui(kelas)
        return pendaftaran

    def batal(self, pengguna, pendaftaran_id):
        pendaftaran = self.__pendaftaran.ambil(pendaftaran_id)   # AB1
        if not pengguna.boleh_akses(pendaftaran.peserta_id):     # AB9 (polimorfisme)
            raise AksesDitolakError("Pendaftaran ini bukan milik Anda.")
        kelas = self.__kelas.ambil(pendaftaran.kelas_id)
        pendaftaran.batalkan()                                   # AB6
        kelas.tambah_kuota()                                     # AB6
        self.__pendaftaran.perbarui(pendaftaran)
        self.__kelas.perbarui(kelas)
        return pendaftaran

    def semua(self):
        return self.__pendaftaran.semua()

    def milik(self, peserta_id):
        hasil = []
        for d in self.__pendaftaran.semua():
            if d.peserta_id == peserta_id:
                hasil.append(d)
        return hasil