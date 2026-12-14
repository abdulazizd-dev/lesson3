cnt=0
sanoq=0
while True:
    son=int(input("Son kiriting >>> "))
    if son == 0:
        break
    else:
        cnt=cnt+son
        sanoq += 1
print(f"Yig'indi >>> {cnt}")
print(f"sonlar soni >>> {sanoq}")        