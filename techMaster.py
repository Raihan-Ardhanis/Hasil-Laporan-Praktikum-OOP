from abc import ABC, abstractmethod

class BarangElektronik(ABC):
    def __init__(self, nama, harga_dasar):
        self.nama = nama
        self.__stok = 0
        self.__harga_dasar = harga_dasar

    def get_stok(self):
        return self.__stok

    def get_harga_dasar(self):
        return self.__harga_dasar

    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {self.__stok} unit.")
    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass


class Laptop(BarangElektronik):
    PAJAK = 0.10

    def __init__(self, nama, harga_dasar, processor):
        super().__init__(nama, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * self.PAJAK
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f"Harga Dasar: Rp {self.get_harga_dasar():,} | Pajak(10%): Rp {int(pajak):,}")

    def hitung_harga_total(self, jumlah):
        harga = self.get_harga_dasar()
        pajak = harga * self.PAJAK
        subtotal = (harga + pajak) * jumlah
        print(f"Beli: {jumlah} unit | Subtotal: Rp {int(subtotal):,}")
        return subtotal


class Smartphone(BarangElektronik):
    PAJAK = 0.05

    def __init__(self, nama, harga_dasar, kamera):
        super().__init__(nama, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * self.PAJAK
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f"Harga Dasar: Rp {self.get_harga_dasar():,} | Pajak(5%): Rp {int(pajak):,}")

    def hitung_harga_total(self, jumlah):
        harga = self.get_harga_dasar()
        pajak = harga * self.PAJAK
        subtotal = (harga + pajak) * jumlah
        print(f"Beli: {jumlah} unit | Subtotal: Rp {int(subtotal):,}")
        return subtotal



def proses_transaksi(daftar_barang):
    print("\n--- STRUK TRANSAKSI ---")
    total = 0

    for i, (barang, jumlah) in enumerate(daftar_barang, start=1):
        print(f"{i}. ", end="")
        barang.tampilkan_detail()   # polymorphism
        total += barang.hitung_harga_total(jumlah)
        print()

    print("-" * 40)
    print(f"TOTAL TAGIHAN: Rp {int(total):,}")



print("--- SETUP DATA ---")

laptop = Laptop("ROG Zephyrus", 20_000_000, "Ryzen 9")
hp = Smartphone("iPhone 13", 15_000_000, "12MP")

laptop.tambah_stok(10)
hp.tambah_stok(-5)
hp.tambah_stok(20)

# keranjang (campuran object -> polymorphism)
keranjang = [
    (laptop, 2),
    (hp, 1)
]

proses_transaksi(keranjang)