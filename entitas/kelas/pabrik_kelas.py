from entitas.kelas.kelas_online import KelasOnline
from entitas.kelas.kelas_reguler import KelasReguler
from inti import InputTidakValidError


class PabrikKelas:
    # membuat objek subclass Kelas sesuai jenisnya

    @staticmethod
    def buat(jenis, id, nama, tarif, kuota_maks, kuota_tersisa=None):
        jenis = str(jenis).strip().lower()
        for tipe in (KelasReguler, KelasOnline):
            if jenis == tipe.JENIS:
                return tipe(id, nama, tarif, kuota_maks, kuota_tersisa)
        raise InputTidakValidError("Jenis kelas harus 'reguler' atau 'online'.")

    @staticmethod
    def from_dict(data):   # dipakai PenyimpananJson (duck typing)
        return PabrikKelas.buat(data["jenis"], data["id"], data["nama"], data["tarif"],
                                data["kuota_maks"], data["kuota_tersisa"])