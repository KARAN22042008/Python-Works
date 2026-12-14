NUM=int(input("Enter a NUMBER:  "))
if NUM<2:
    print("Number is not prime number")
else:
    prime=True
    for i in range(2,NUM):
        if NUM%i==0:
            prime=False
            break
    if prime:
        print("NUMBER IS PRIME NUMBER")
    else:
        print("NUMBER IS NOT A PRIME NUMBER")

NUMBER=int(input("Enter a number :  "))
if NUMBER<2:
    print("NUMBER IS NOT A PRIME NUMBER")
elif NUMBER%2==0 and NUMBER%3==0:
    print("NUMBER IS NOT PRIME")
else:
    print("Number is PRIME number",NUMBER)

