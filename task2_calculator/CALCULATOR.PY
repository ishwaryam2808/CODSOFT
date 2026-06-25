def addition(a, b):
    return a + b
def subtraction(a, b):
    return a - b        
def multiplication(a, b):
    return a * b        
def division(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b    
operations = {
    '+': addition,
    '-': subtraction,
    '*': multiplication,
    '/': division
}
def Cal_C():
    num1 = float(input("Enter the first number: "))
    
    flag=True
    while flag:
        for op in operations:
            print(op)
        operator = input("Enter an operator from the above list: ") 
        num2 = float(input("Enter the second number: "))        
        op_func=operations[operator]
        result=op_func(num1,num2)
        print(f"{num1} {operator} {num2} = {result}")
        choice = input(f"enter 'y' to continue the {result}, 'n' to new calculation,'x' to exit : ").lower()
        if choice == 'y':
            num1 = result
        
        elif choice == 'n':
            flag = False
            Cal_C()
        else:
            flag = False
            print()
            
            
            print("Exiting the calculator. Goodbye!")
            print()
            print('^_^')
            break
calculation = Cal_C()
