def hanoi(n,a,b,c):
    if n == 1:
        print("{} kulesinden al, {} kulesine bırak".format(a,c))
    else:
        hanoi(n-1,a,c,b)
        hanoi(1,a,b,c)
        hanoi(n-1,b,a,c)

hanoi(25,"A","B","C")