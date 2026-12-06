from entitas.pengguna.pengguna import Pengguna


class Admin(Pengguna):
    FIELDS = ("id", "username", "nama", "password")

    def __init__(self, id, username, nama, password):
        super().__init__(id, nama, password)
        self.__username = username

    @property
    def username(self):
        return self.__username

    @property
    def identitas_login(self):
        return self.__username

    def boleh_akses(self, peserta_id):
        return True   # admin boleh mengakses data semua peserta