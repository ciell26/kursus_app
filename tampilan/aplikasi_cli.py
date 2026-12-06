from tampilan.menu_admin import MenuAdmin
from tampilan.menu_dasar import MenuDasar
from tampilan.menu_peserta import MenuPeserta


class AksesPeserta(MenuDasar):
    JUDUL = "AKSES PESERTA"

    def __init__(self, auth, kelas, pendaftaran, pembayaran):
        self.__auth = auth
        self.__kelas = kelas
        self.__pendaftaran = pendaftaran
        self.__pembayaran = pembayaran

    def daftar_aksi(self):
        return [("Login", self.__login),
                ("Registrasi", self.__registrasi)]

    def __login(self):
        peserta = self.__auth.login_peserta(self.tanya("Email"), self.tanya("Password"))
        MenuPeserta(peserta, self.__kelas, self.__pendaftaran, self.__pembayaran).jalankan()

    def __registrasi(self):
        peserta = self.__auth.registrasi(self.tanya("Nama"), self.tanya("Email"),
                                         self.tanya("Password"))
        return f"Registrasi berhasil: {peserta}\nSilakan login."


class AplikasiCLI(MenuDasar):
    # layar awal: pilih peran
    JUDUL = "SISTEM MANAJEMEN KURSUS - PILIH PERAN"
    LABEL_KELUAR = "Keluar aplikasi"

    def __init__(self, auth, kelas, pendaftaran, pembayaran):
        self.__auth = auth
        self.__kelas = kelas
        self.__pendaftaran = pendaftaran
        self.__pembayaran = pembayaran

    def daftar_aksi(self):
        return [("Admin", self.__masuk_admin),
                ("Peserta", self.__masuk_peserta)]

    def __masuk_admin(self):
        admin = self.__auth.login_admin(self.tanya("Username"), self.tanya("Password"))
        MenuAdmin(admin, self.__auth, self.__kelas,
                  self.__pendaftaran, self.__pembayaran).jalankan()

    def __masuk_peserta(self):
        AksesPeserta(self.__auth, self.__kelas,
                     self.__pendaftaran, self.__pembayaran).jalankan()

    def jalankan(self):
        try:
            super().jalankan()
        except (KeyboardInterrupt, EOFError):
            print("\nAplikasi dihentikan.")
        else:
            print("Terima kasih. Semua data sudah tersimpan.")