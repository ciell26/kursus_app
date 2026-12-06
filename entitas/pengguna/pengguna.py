import hashlib
from abc import ABC, abstractmethod

from inti import InputTidakValidError, SerializableMixin


class Pengguna(ABC, SerializableMixin):
    def __init__(self, id, nama, password):
        self.__id = id
        self.nama = nama              # lewat setter, tervalidasi
        self.__password = password    # sudah dalam bentuk hash

    @property
    def id(self):
        return self.__id

    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, nilai):
        nilai = str(nilai).strip()
        if not nilai:
            raise InputTidakValidError("Nama tidak boleh kosong.")
        self.__nama = nilai

    @property
    def password(self):
        return self.__password

    @property
    @abstractmethod
    def identitas_login(self):
        pass

    @abstractmethod
    def boleh_akses(self, peserta_id):
        pass

    def cocok_login(self, identitas, password):
        return (self.identitas_login.lower() == identitas.strip().lower()
                and self.__password == Pengguna.buat_hash(password))

    @staticmethod
    def buat_hash(password):
        password = str(password).strip()
        if not password:
            raise InputTidakValidError("Password tidak boleh kosong.")
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def __str__(self):
        return f"{self.id} | {self.nama} | {self.identitas_login}"