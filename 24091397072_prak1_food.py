class MenuItem:
    def __init__(self, name, price, details):
        self.name = name
        self.price = price
        self.details = details

    def InfoMenu(self):
        return f"{self.name}: ${self.price} ({self.details})"

    # Menghitung total harga dan diskon
    def total_harga(self, quantity):
        total = self.price * quantity   
        if quantity >= 3:
            total *= 0.9
        return total

# Daftar menu
menu_items = [
    MenuItem("Sandwich", 5, "330kcal"),
    MenuItem("Chocolate Cake", 4, "450kcal"),
    MenuItem("Cream Puff", 2, "180kcal"),
    MenuItem("Coffee", 3, "180mL"),
    MenuItem("Orange Juice", 2, "350mL"),
    MenuItem("Espresso", 3, "30mL")
]

# Menampilkan menu 
print("Menu:")
for index, item in enumerate(menu_items, start=1):
    print(f"{index}. {item.InfoMenu()}")

print("============================")

# Memilih menu
pesanan = []
while True:
    menu_number = int(input("Enter menu item number (0 to finish): "))
    if menu_number == 0:
        break
    if 1 <= menu_number <= len(menu_items):
        chosen_item = menu_items[menu_number - 1]
        quantity = int(input(f"How many meals would you like to purchase? (10% off for 3 or more): "))
        pesanan.append((chosen_item, quantity))
    else:
        print("Invalid menu number.")

# Hitung total semua pesanan
total_akhir = 0
for item, qty in pesanan:
    subtotal = item.total_harga(qty)
    total_akhir += subtotal
print(f"\nTotal to pay: ${round(total_akhir)}")
