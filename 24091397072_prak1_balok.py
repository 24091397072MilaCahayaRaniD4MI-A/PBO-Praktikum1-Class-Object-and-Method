class Balok:
    def __init__(self, panjang, lebar, tinggi):
        self.panjang = panjang
        self.lebar = lebar
        self.tinggi = tinggi

    def volume(self):
        return self.panjang * self.lebar * self.tinggi

    def luas_permukaan(self):
        return 2 * (self.panjang * self.lebar + self.panjang * self.tinggi + self.lebar * self.tinggi)

# Objek balok pertama
balok1 = Balok(7, 5, 6)
print("Balok 1")
print("Panjang:", balok1.panjang, "Lebar:", balok1.lebar, "Tinggi:", balok1.tinggi)
print("Volume:", balok1.volume())
print("Luas Permukaan:", balok1.luas_permukaan())
print()

# Objek balok kedua
balok2 = Balok(11, 4, 9)
print("Balok 2")
print("Panjang:", balok2.panjang, "Lebar:", balok2.lebar, "Tinggi:", balok2.tinggi)
print("Volume:", balok2.volume())
print("Luas Permukaan:", balok2.luas_permukaan())
