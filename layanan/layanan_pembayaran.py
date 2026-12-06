from entitas import Pembayaran
from inti import AksesDitolakError, InputTidakValidError


class LayananPembayaran:
    # proses pembayaran dan riwayatnya

    def __init__(self, penyimpanan_pembayaran, penyimpanan_pendaftaran,
                 penyimpanan_kelas, daftar_metode):
        self.__pembayaran = penyimpanan_pembayaran
        self.__pendaftaran = penyimpanan_pendaftaran
        self.__kelas = penyimpanan_kelas
        self.__metode = {}
        for metode in daftar_metode:
            self.__metode[metode.NAMA] = metode

    def nama_metode(self):
        return list(self.__metode)

    def bayar(self, pengguna, pendaftaran_id, nama_metode):
        pendaftaran = self.__pendaftaran.ambil(pendaftaran_id)   # AB1
        if not pengguna.boleh_akses(pendaftaran.peserta_id):     # AB9
            raise AksesDitolakError("Pendaftaran ini bukan milik Anda.")
        metode = self.__metode.get(str(nama_metode).strip().lower())
        if metode is None:                                       # AB7
            raise InputTidakValidError(
                f"Metode harus salah satu dari: {', '.join(self.nama_metode())}.")
        kelas = self.__kelas.ambil(pendaftaran.kelas_id)
        biaya_kelas = kelas.hitung_biaya()                      # AB4 (polimorfisme)
        biaya_admin = metode.hitung_biaya_admin(biaya_kelas)    # AB5 (polimorfisme)
        pembayaran = Pembayaran(self.__pembayaran.id_berikutnya(), pendaftaran.id,
                                metode.NAMA, biaya_kelas, biaya_admin)
        pendaftaran.tandai_lunas()                              # AB5
        self.__pembayaran.tambah(pembayaran)
        self.__pendaftaran.perbarui(pendaftaran)
        return pembayaran

    def semua(self):
        return self.__pembayaran.semua()

    def milik(self, peserta_id):
        hasil = []
        for b in self.__pembayaran.semua():
            if self.__pendaftaran.ambil(b.pendaftaran_id).peserta_id == peserta_id:
                hasil.append(b)
        return hasil