from entitas import Admin, Peserta
from tampilan.menu_admin import MenuAdmin
from tampilan.menu_dasar import MenuDasar
from tampilan.menu_peserta import MenuPeserta


class AplikasiCLI(MenuDasar):
    # layar awal: login terpadu dan registrasi peserta
    JUDUL = "SISTEM MANAJEMEN KURSUS"
    LABEL_KELUAR = "Keluar aplikasi"

    def __init__(self, auth, kelas, pendaftaran, pembayaran):
        self.__auth = auth
        self.__kelas = kelas
        self.__pendaftaran = pendaftaran
        self.__pembayaran = pembayaran

    def daftar_aksi(self):
        return [("Login", self.__login),
                ("Registrasi Peserta", self.__registrasi)]

    def __login(self):
        pengguna = self.__auth.login(self.tanya("Username / Email"), self.tanya("Password"))
        if isinstance(pengguna, Admin):
            MenuAdmin(pengguna, self.__auth, self.__kelas,
                      self.__pendaftaran, self.__pembayaran).jalankan()
        else:
            MenuPeserta(pengguna, self.__kelas,
                        self.__pendaftaran, self.__pembayaran).jalankan()

    def __tanya_email_valid(self):
        while True:
            email = self.tanya("Email")
            if Peserta.email_valid(email):
                return email
            print("[GAGAL] Format email tidak valid. Silakan masukkan email yang benar.")

    def __registrasi(self):
        nama = self.tanya("Nama")
        email = self.__tanya_email_valid()
        password = self.tanya("Password")
        peserta = self.__auth.registrasi(nama, email, password)
        return f"Registrasi berhasil: {peserta}\nSilakan login."

    def jalankan(self):
        try:
            super().jalankan()
        except (KeyboardInterrupt, EOFError):
            print("\nAplikasi dihentikan.")
        else:
            print("Terima kasih. Semua data sudah tersimpan.")