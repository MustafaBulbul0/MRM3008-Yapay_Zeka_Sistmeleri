def siralama(arr):
    uzunluk = len(arr)
    for i in range(0, uzunluk):
        degisim = False
        for j in range (0, uzunluk - 1 - i): 
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                degisim=True
        if not degisim:
            break
    print(arr)

siralama([3,5,2,6])