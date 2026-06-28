# Basic calculator of add, sub, multiply, divide, avg
def add(num1, num2):
    return num1+num2

def sub(num1, num2):
    return num1-num2

def multiply(num1, num2):
    return num1*num2

def divide(num1, num2):
    return num1/num2

def avg(num1, num2):
    return (num1+num2)/2

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Please select a operation: \n" \
      "1. Addition \n" \
      "2. Subtraction \n" \
      "3. Multiplication \n" \
      "4. Division \n" \
      "5.Average \n" )

select = int(input("Enter number 1,2,3,4,5 for operarion\n"))


if(select == 1):
    print(num1, "+", num2, "=", add(num1,num2))

elif(select == 2):
    print(num1, "-", num2, "=", sub(num1,num2))

elif(select == 3):
    print(num1, "*", num2, "=", multiply(num1,num2))

elif(select == 4):
    print(num1, "/", num2, "=", divide(num1,num2))

elif(select == 5):
    print("(", num1,"+", num2,")", "/2 = ", avg(num1,num2) )

else:
    print("Invalid operaton! Please try again")