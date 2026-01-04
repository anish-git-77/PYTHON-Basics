def prime(n):
    s=n
    prime_check=True
    for i in range(2,n):
        if s%i==0:
            prime_check=False
            break
    if prime_check==True:
        print("no is prime")
    else:
        print("no is  not prime")
prime(9)
prime(3)




