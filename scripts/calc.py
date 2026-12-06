print("calc")
operation = str(input("operation"))
num1 = int(input("First number"))
num2 = int(input("Second number"))

if operation == '+':
    print(num1 + num2)
elif operation == '-':
    print(num1 - num2)
elif operation == '/':
    print(num1 / num2)
elif operation == '*':
    print(num1 * num2)