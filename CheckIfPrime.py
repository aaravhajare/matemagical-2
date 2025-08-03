import math

n = int(input("Enter a number"))

if n > 1 :

    for i in range(2 , int(math.sqrt(n)) + 1) :

        if  (n % i) == 0 :
            print(n , "not a prime number")

    else : 
        print(n , "is a prime number")

else : 
    print(n , " is not a prime number")