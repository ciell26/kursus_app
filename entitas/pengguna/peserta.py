from entitas.pengguna.pengguna import Pengguna
from inti import InputTidakValidError


class Peserta(Pengguna):
    FIELDS = ("id", "nama", "email", "password")

    def __init__(self, id, nama, email, password):
        super().__init__(id, nama, password)
        self.email = email    # lewat setter, tervalidasi

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, nilai):
        nilai = str(nilai).strip()
        if not Peserta.email_valid(nilai):
            raise InputTidakValidError("Format email tidak valid.")
        self.__email = nilai

    @property
    def identitas_login(self):
        return self.__email

    def boleh_akses(self, peserta_id):
        return self.id == peserta_id   # AB9

    def cocok_login(self, identitas, password):
        kunci = identitas.strip()
        cocok_identitas = (kunci == self.nama
                           or kunci.lower() == self.__email.lower())
        return cocok_identitas and self.password == Pengguna.buat_hash(password)

    @staticmethod
    def email_valid(email):
        # contoh valid: nama@domain.com
        if email.count("@") != 1 or " " in email:
            return False
        nama, domain = email.split("@")
        return len(nama) > 0 and "." in domain.strip(".")