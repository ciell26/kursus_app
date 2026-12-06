import json
import os

from inti import DataTidakDitemukanError, KursusError


class PenyimpananJson:
    # satu-satunya class yang membaca dan menulis file JSON

    def __init__(self, path, model, awalan_id, label):
        self.__path = path
        self.__model = model            # class pembuat objek, mis. Peserta
        self.__awalan_id = awalan_id    # mis. "P" -> P001, P002, ...
        self.__label = label            # nama data untuk pesan kesalahan
        self.__data = self.__muat()

    def __muat(self):
        try:
            with open(self.__path, encoding="utf-8") as f:
                isi = f.read().strip()
        except FileNotFoundError:
            return []   # file belum ada: mulai dengan data kosong
        if not isi:
            return []   # file kosong
        try:
            data = []
            for item in json.loads(isi):
                data.append(self.__model.from_dict(item))   # duck typing
            return data
        except (json.JSONDecodeError, KeyError, TypeError):
            raise KursusError(f"File {self.__path} rusak atau formatnya tidak sesuai.")

    def __tulis(self):
        os.makedirs(os.path.dirname(self.__path), exist_ok=True)
        isi = []
        for obj in self.__data:
            isi.append(obj.to_dict())   # duck typing
        with open(self.__path, "w", encoding="utf-8") as f:
            json.dump(isi, f, indent=2, ensure_ascii=False)

    def semua(self):
        return list(self.__data)   # salinan, agar list asli tidak diubah dari luar

    def cari(self, id):
        for obj in self.__data:
            if obj.id == id:
                return obj
        return None

    def ambil(self, id):
        obj = self.cari(id)
        if obj is None:
            raise DataTidakDitemukanError(f"{self.__label} dengan ID {id} tidak ditemukan.")
        return obj

    def tambah(self, obj):
        self.__data.append(obj)
        self.__tulis()

    def perbarui(self, obj):
        for i in range(len(self.__data)):
            if self.__data[i].id == obj.id:
                self.__data[i] = obj
                self.__tulis()
                return
        raise DataTidakDitemukanError(f"{self.__label} dengan ID {obj.id} tidak ditemukan.")

    def id_berikutnya(self):
        terbesar = 0
        for obj in self.__data:
            nomor = int(obj.id[len(self.__awalan_id):])   # "P007" -> 7
            if nomor > terbesar:
                terbesar = nomor
        return f"{self.__awalan_id}{terbesar + 1:03d}"