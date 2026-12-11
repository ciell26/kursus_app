from abc import ABC, abstractmethod

from inti import KursusError


class MenuDasar(ABC):
    # perulangan menu yang dipakai semua menu
    JUDUL = ""
    LABEL_KELUAR = "Kembali"

    @abstractmethod
    def daftar_aksi(self):
        # list berisi pasangan (label, method)
        pass

    @staticmethod
    def tanya(label):
        return input(f"{label}: ").strip()

    @staticmethod
    def format_daftar(judul, daftar, pesan_kosong="(belum ada data)"):
        baris = [f"\n--- {judul} ---"]
        if not daftar:
            baris.append(pesan_kosong)
        for item in daftar:
            baris.append(str(item))   # memanggil __str__ milik masing-masing objek
        return "\n".join(baris)

    def __tampilkan(self, aksi):
        print(f"\n=== {self.JUDUL} ===")
        for nomor, (label, _) in enumerate(aksi, start=1):
            print(f"{nomor}. {label}")
        print(f"0. {self.LABEL_KELUAR}")

    def jalankan(self):
        aksi = self.daftar_aksi()
        while True:
            self.__tampilkan(aksi)
            try:
                pilihan = self.tanya("Pilih menu")
                if pilihan == "0":
                    break
                if pilihan not in [str(n) for n in range(1, len(aksi) + 1)]:
                    print("[GAGAL] Pilihan menu tidak dikenal.")
                    continue
                hasil = aksi[int(pilihan) - 1][1]()
            except KursusError as e:
                print(f"[GAGAL] {e}")   # aplikasi tetap berjalan
            else:
                if hasil:
                    print(hasil)