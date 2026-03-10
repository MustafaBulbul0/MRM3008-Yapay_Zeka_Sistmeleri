def sihirli_kare (n):
    if n%2 == 0:
        raise ValueError("Bu algoritma tek sayılar içindir.")
    m = [[0 for i in range(n)] for j in range(n)]
    i = 0
    j = n//2
    num = 1
    while num <= n**2:
        m[i][j] = num
        num += 1
        newi = (i-1) % n
        newj = (j+1) % n
        if m[newi][newj]:
            i += 1
        else:
            i = newi
            j = newj
    
    return m

for i in sihirli_kare(3):
    print(i)