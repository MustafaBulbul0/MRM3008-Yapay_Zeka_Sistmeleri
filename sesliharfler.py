deger = input("Metin girin: ")

sesli_harfler = "aeıioöuüAEİIÖOU"

for harf in deger:
    if harf in sesli_harfler:
        print(harf)