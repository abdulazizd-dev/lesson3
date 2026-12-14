son=1
n=30
for son in range(son,n,1):
    if son % 5 == 0 and son % 3 == 0:
        print("FizzBuzz")
    elif son % 5 == 0:
        print("Fizz")
    elif son % 3 == 0:
        print("Buzz")      
    else:
        print(son)     