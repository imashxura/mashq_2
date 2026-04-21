# mashq_2
class Dokon:
    def __init__(self, nomi, manzil, mahsulot_nomi, narx):
        self.nomi = nomi
        self.manzil = manzil
        self.mahsulot_nomi = mahsulot_nomi
        self.narx = narx

    def sell(self, quantity):
        return self.narx * quantity

    def change_price(self, new_price):
        self.narx = new_price
        return self.narx


d1 = Dokon("Market", "Toshkent", "Non", 3000)
print(d1.sell(5))
print(d1.change_price(3500))
