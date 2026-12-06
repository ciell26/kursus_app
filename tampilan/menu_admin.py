from tampilan.menu_dasar import MenuDasar


class MenuAdmin(MenuDasar):
    JUDUL = "MENU ADMIN"
    LABEL_KELUAR = "Logout"

    def __init__(self, admin, auth, kelas, pendaftaran, pembayaran):
        self.__admin = admin
        self.__auth = auth
        self.__kelas = kelas
        self.__pendaftaran = pendaftaran
        self.__pembayaran = pembayaran

    def daftar_aksi(self):
        return [("Lihat peserta", self.__lihat_peserta),
                ("Tambah kelas", self.__tambah_kelas),
                ("Ubah kelas", self.__ubah_kelas),
                ("Lihat kelas", self.__lihat_kelas),
                ("Lihat semua pendaftaran", self.__lihat_pendaftaran),
                ("Batalkan pendaftaran", self.__batal),
                ("Lihat semua pembayaran", self.__lihat_pembayaran)]

    def __lihat_peserta(self):
        return self.format_daftar("Daftar Peserta", self.__auth.semua_peserta())

    def __tambah_kelas(self):
        kelas = self.__kelas.tambah(self.tanya("Jenis (reguler/online)"),
                                    self.tanya("Nama kelas"),
                                    self.tanya("Tarif"),
                                    self.tanya("Kuota"))
        return f"Kelas tersimpan: {kelas}"

    def __ubah_kelas(self):
        print(self.__lihat_kelas())
        kelas = self.__kelas.ambil(self.tanya("ID kelas"))
        print("Kosongkan isian jika tidak ingin diubah.")
        nama = self.tanya("Nama baru") or kelas.nama
        tarif = self.tanya("Tarif baru") or kelas.tarif
        kuota = self.tanya("Kuota maksimal baru") or kelas.kuota_maks
        kelas = self.__kelas.ubah(kelas.id, nama, tarif, kuota)
        return f"Kelas diperbarui: {kelas}"

    def __lihat_kelas(self):
        return self.format_daftar("Daftar Kelas", self.__kelas.semua())

    def __lihat_pendaftaran(self):
        return self.format_daftar("Semua Pendaftaran", self.__pendaftaran.semua())

    def __batal(self):
        print(self.__lihat_pendaftaran())
        pendaftaran = self.__pendaftaran.batal(self.__admin, self.tanya("ID pendaftaran"))
        return f"Pendaftaran dibatalkan: {pendaftaran}"

    def __lihat_pembayaran(self):
        return self.format_daftar("Semua Pembayaran", self.__pembayaran.semua())