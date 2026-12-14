import random

inson_achko = 0
kampyuter_achko = 0
ls = ["tosh", "qaychi", "qogoz"] # tosh > qaychini | qaychi > qogozni | qogoz > toshni
while True:
    inson = int(input("1. tosh\n2.qaychi\n3.qogoz\n >>>"))
    kampyuter = random.randint(1,3)
    print("kampyuter: ",ls[kampyuter-1])
    if inson == 1:
        if kampyuter == 1 :
            print("durang")
        elif kampyuter == 2:
            inson_achko += 1
            print("odamga achko")
        else:
            kampyuter_achko += 1
            print("kampyuterga achko")

    elif inson == 2:
        if kampyuter == 1 :
            kampyuter_achko += 1
            print("kampyuterga achko")
        elif kampyuter == 2:
            print("durang")
        else:
            inson_achko += 1
            print("odamga achko")
    elif inson == 3:
        if kampyuter == 1 :
            inson_achko += 1
            print("odamga achko")
        elif kampyuter == 2:
            kampyuter_achko += 1
            print("kampyuterga achko")
        else:
            print("durang")

    if inson_achko == 3:
        print("inson yutdi !!!")
        break
    elif kampyuter_achko == 3:
        print("kampyuter yutdi !!!")
        break
