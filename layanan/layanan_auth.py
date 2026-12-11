from entitas import Pengguna, Peserta
from inti import InputTidakValidError, LoginGagalError


class LayananAuth:
    # login, registrasi, dan data pengguna

    def __init__(self, penyimpanan_admin, penyimpanan_peserta):
        self.__admin = penyimpanan_admin
        self.__peserta = penyimpanan_peserta

    def login(self, identitas, password):
        for penyimpanan in (self.__admin, self.__peserta):
            for pengguna in penyimpanan.semua():
                if pengguna.cocok_login(identitas, password):    # AB8
                    return pengguna
        raise LoginGagalError("Akun atau password salah.")

    def login_admin(self, username, password):
        return self.__login(self.__admin, username, password)

    def login_peserta(self, email, password):
        return self.__login(self.__peserta, email, password)

    def registrasi(self, nama, email, password):
        email = email.strip()
        for p in self.__peserta.semua():             # AB10
            if p.email.lower() == email.lower():
                raise InputTidakValidError("Email sudah dipakai akun lain.")
        peserta = Peserta(self.__peserta.id_berikutnya(), nama, email,
                          Pengguna.buat_hash(password))
        self.__peserta.tambah(peserta)
        return peserta

    def semua_peserta(self):
        return self.__peserta.semua()

    @staticmethod
    def __login(penyimpanan, identitas, password):
        for pengguna in penyimpanan.semua():
            if pengguna.cocok_login(identitas, password):    # AB8
                return pengguna
        raise LoginGagalError("Akun atau password salah.")