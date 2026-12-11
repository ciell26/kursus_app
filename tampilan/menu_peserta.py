from tampilan.menu_dasar import MenuDasar


class MenuPeserta(MenuDasar):
    JUDUL = "MENU PESERTA"
    LABEL_KELUAR = "Logout"

    def __init__(self, peserta, kelas, pendaftaran, pembayaran):
        self.__peserta = peserta
        self.__kelas = kelas
        self.__pendaftaran = pendaftaran
        self.__pembayaran = pembayaran

    def daftar_aksi(self):
        return [("Lihat kelas", self.__lihat_kelas),
                ("Daftar kelas", self.__daftar),
                ("Bayar pendaftaran", self.__bayar),
                ("Batalkan pendaftaran", self.__batal),
                ("Pendaftaran saya", self.__lihat_pendaftaran),
                ("Riwayat pembayaran saya", self.__lihat_pembayaran)]

    def __lihat_kelas(self):
        return self.format_daftar("Daftar Kelas", self.__kelas.semua())

    def __daftar(self):
        print(self.__lihat_kelas())
        pendaftaran = self.__pendaftaran.daftar(self.__peserta, self.tanya("ID kelas"))
        return f"Pendaftaran berhasil: {pendaftaran}"

    def __bayar(self):
        print(self.__lihat_pendaftaran())
        pendaftaran_id = self.tanya("ID pendaftaran")
        metode = self.tanya(f"Metode ({'/'.join(self.__pembayaran.nama_metode())})")
        pembayaran = self.__pembayaran.bayar(self.__peserta, pendaftaran_id, metode)
        return (f"Pembayaran berhasil: {pembayaran}\n"
                f"Rincian: biaya kelas Rp{pembayaran.biaya_kelas:,} + "
                f"biaya admin Rp{pembayaran.biaya_admin:,}")

    def __batal(self):
        print(self.__lihat_pendaftaran())
        pendaftaran = self.__pendaftaran.batal(self.__peserta, self.tanya("ID pendaftaran"))
        return f"Pendaftaran dibatalkan: {pendaftaran}"

    def __lihat_pendaftaran(self):
        return self.format_daftar(
            "Pendaftaran Saya",
            self.__pendaftaran.milik(self.__peserta.id),
            "Belum terdaftar di kelas manapun.",
        )

    def __lihat_pembayaran(self):
        return self.format_daftar("Riwayat Pembayaran Saya",
                                  self.__pembayaran.milik(self.__peserta.id))