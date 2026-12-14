son = int(input("Son kiriting: "))
if son <= 1:
    print("Tub son emas")
else:
    tub = True
    for i in range(2, int(son ** 0.5) + 1):
        if son % i == 0:
            tub = False
            break
    if tub:
        print("Tub son")
    else:
        print("Tub son emas")