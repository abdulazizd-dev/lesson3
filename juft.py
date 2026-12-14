n=int(input("n ga qiymat bering >>> "))
son=1
cnt=0
while son<=n:
    if son%2==0:
        cnt=cnt+son
    son+=1
print(cnt)        