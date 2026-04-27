#for loop of all numbers between 1 and 1000
#could be a while loop aswell, checking if the count is less than 1000 and continue looping. A for loop is just simpler and doesnt need a counter.
for num in range(1, 1001):
    # % means mod, so if the remainer of dividing num by 15 is 0, means it's fully divisible by 15. and so on for 3 and 5
    if num % 15 == 0:
        print("fizzbuzz")
    elif num % 5 == 0:
        print("buzz")
    elif num % 3 == 0:
        print("fizz")
    else:
        #if the number isnt divisible by 3, 5, or 15, the number is just printed
        print(num)