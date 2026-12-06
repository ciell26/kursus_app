class KursusError(Exception):
    # induk semua kesalahan aplikasi, ditangkap di MenuDasar
    pass


class DataTidakDitemukanError(KursusError):
    # AB1: peserta/kelas/pendaftaran tidak ada
    pass


class PendaftaranGandaError(KursusError):
    # AB2: peserta sudah terdaftar aktif di kelas yang sama
    pass


class KuotaPenuhError(KursusError):
    # AB3: kuota kelas sudah habis
    pass


class StatusTidakValidError(KursusError):
    # AB5, AB6: aksi dilakukan pada status pendaftaran yang salah
    pass


class InputTidakValidError(KursusError):
    # AB7, AB10, AB11: input tidak lolos validasi
    pass


class LoginGagalError(KursusError):
    # AB8: akun atau password salah
    pass


class AksesDitolakError(KursusError):
    # AB9: peserta mengakses data milik orang lain
    pass