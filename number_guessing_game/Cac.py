
x = float(input("Enter the the first Number : "))
y = float(input("Enter the second number : "))
operator = input("Enter any sign(+,-,*,/) : ")

try:
    if operator == '+':
        print(f"Answer : {x+y}")
    elif operator == '-':
        print(f"Answer : {x-y}")
    elif operator == '*':
        print(f"Answer : {x*y}")
    elif operator == '/':
        print(f"Answer : {x/y}")
except:
    print("Enter the valid Operator")