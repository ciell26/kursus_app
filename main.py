import os

from entitas import Admin, EWallet, PabrikKelas, Pembayaran, Pendaftaran, Peserta, Transfer, Tunai
from inti import KursusError
from layanan import LayananAuth, LayananKelas, LayananPembayaran, LayananPendaftaran
from penyimpanan import PenyimpananJson
from tampilan import AplikasiCLI

FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def buat_penyimpanan(nama_file, model, awalan_id, label):
    return PenyimpananJson(os.path.join(FOLDER_DATA, nama_file), model, awalan_id, label)


def main():
    try:
        admin = buat_penyimpanan("admin.json", Admin, "A", "Admin")
        peserta = buat_penyimpanan("peserta.json", Peserta, "P", "Peserta")
        kelas = buat_penyimpanan("kelas.json", PabrikKelas, "K", "Kelas")
        pendaftaran = buat_penyimpanan("pendaftaran.json", Pendaftaran, "D", "Pendaftaran")
        pembayaran = buat_penyimpanan("pembayaran.json", Pembayaran, "B", "Pembayaran")
    except KursusError as e:
        print(f"[GAGAL] Data tidak dapat dimuat: {e}")
        return
    AplikasiCLI(
        LayananAuth(admin, peserta),
        LayananKelas(kelas),
        LayananPendaftaran(pendaftaran, kelas),
        LayananPembayaran(pembayaran, pendaftaran, kelas, [Tunai(), Transfer(), EWallet()]),
    ).jalankan()


if __name__ == "__main__":
    main()