while True:
    n = int(input("enter n:"))
    if n == -99:
        break
    elif n < 0:
        print("error")
    else:
        fact = 1
        for i in range(1, 1+n):
            fact = fact * i
        print(fact)
