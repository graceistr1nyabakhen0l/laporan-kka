from abc import ABC, abstractmethod
 
# --- 1. ABSTRACTION & ENCAPSULATION ---
class BarangElektronik(ABC):
    def __init__(self, nama, stok, harga_dasar):
        self.nama = nama
        # Private Attributes (Encapsulation)
        self.__stok = stok
        self.__harga_dasar = harga_dasar

    # Getter untuk stok
    def get_stok(self):
        return self.__stok

    # Getter untuk harga dasar
    def get_harga_dasar(self):
        return self.__harga_dasar

    # Setter dengan validasi (Encapsulation)
    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
            return False
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")
            return True

    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass

# --- 2. INHERITANCE & POLYMORPHISM ---
class Laptop(BarangElektronik):
    def __init__(self, nama, stok, harga_dasar, processor):
        super().__init__(nama, stok, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.10
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f"Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak(10%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak = self.get_harga_dasar() * 0.10
        return (self.get_harga_dasar() + pajak) * jumlah

class Smartphone(BarangElektronik):
    def __init__(self, nama, stok, harga_dasar, kamera):
        super().__init__(nama, stok, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.05
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f"Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak(5%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak = self.get_harga_dasar() * 0.05
        return (self.get_harga_dasar() + pajak) * jumlah

# --- 3. FITUR KERANJANG BELANJA (Polymorphism in Action) ---
def proses_transaksi(daftar_barang):
    print("\n--- STRUK TRANSAKSI ---")
    total_tagihan = 0
    for i, item in enumerate(daftar_barang, 1):
        objek = item['objek']
        qty = item['qty']
        
        objek.tampilkan_detail()
        subtotal = objek.hitung_harga_total(qty)
        print(f"Beli: {qty} unit | Subtotal: Rp {subtotal:,.0f}\n")
        total_tagihan += subtotal
        
    print("-------------------------------")
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")
    print("-------------------------------")

# --- 4. EKSEKUSI SESUAI ALUR (User Story) ---
if __name__ == "__main__":
    print("--- SETUP DATA ---")
    # 1) Admin membuat data produk
    laptop1 = Laptop("ROG Zephyrus", 0, 20000000, "Ryzen 9")
    hp1 = Smartphone("iPhone 13", 0, 15000000, "12MP")

    # 2) Admin mengisi stok (termasuk tes angka negatif)
    laptop1.tambah_stok(10)
    hp1.tambah_stok(-5) # Akan gagal
    hp1.tambah_stok(20)

    # 3) User membeli 2 Laptop dan 1 Smartphone
    keranjang = [
        {"objek": laptop1, "qty": 2},
        {"objek": hp1, "qty": 1}
    ]

    # 4) Tampilkan output struk
    proses_transaksi(keranjang)