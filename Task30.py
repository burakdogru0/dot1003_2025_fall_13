print("dumb calculator v0.1 If you want to exit, enter 0")
total_number = 0
sum = 0
odd = 0
even = 0
my_flag = True
while my_flag:
    my_input = int(input("Please enter a number: "))
    if my_input != 0:
        total_number = total_number + 1
        sum = sum + my_input
        if my_input % 2 == 0:
            even = even + 1
        else:
            odd = odd + 1
    else:
        my_flag = False

p