def print_factors(number):
    print("the factors of",number,"are:")
    for i in range(1, number + 1):
        if number % i == 0:
            print(i)
#taking input from the user 
number = int(input("enter your number to find its factors: "))
#calling our function
print_factors(number)