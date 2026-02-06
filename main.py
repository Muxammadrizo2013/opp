# 1
class Book:
    def __init__(self,author,name,price):
        self.mualif=author
        self.nomi=name
        self.narx=price
    def __str__(self):
      return f'{self.mualif} isimli inson 2026-yil {self.nomi} nomli kitobni yaratdi va u kitobni narxi {self.narx} som deb baholandi'
obj=Book("Muxammadrizo","kelajak hayot",200000)       
print(obj)
# 2
class Class:
    def __init__(self,name,age):
        self.ism=name
        self.yosh=age
    def __str__(self):
        return f"mening ismimi {self.ism} menining yoshim {self.yosh}"
obj=Class("muhammadrizo",12)
print(obj)
# 4
class Sinf:
    def __init__(self,name):
        self.isim=name
    def __str__(self):
        return f"4-b sinfidan {self.isim}  degan bola chimpionatda 1-o'rinni oldi"
obj=Sinf("behruz")
print(obj)
# 5
