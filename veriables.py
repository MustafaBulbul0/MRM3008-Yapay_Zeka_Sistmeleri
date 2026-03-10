
degisken_turleri = [10, 3.14, "Merhaba", [1,2,3], (4,5,6), {"ad": "Ali", "yas": 30}, {1,2,3}]

for i in degisken_turleri:
    print("Değişken: {}, Tür: {}".format(i, type(i)))

# dir () fonksiyonu, bir nesnenin sahip olduğu özellikleri ve metodları listeleyen bir yerleşik Python fonksiyonudur.

d = "a"

for i in dir(d):
    print(i)