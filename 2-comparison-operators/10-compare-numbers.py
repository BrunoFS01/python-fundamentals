# Activity 10 - Comparare numbers

print ("Compare two numbers to find out which one is larger.")
number1 = float(input("Enter the first number:"))
number2 = float(input("Enter the second number:"))

if number1 == number2:
    print (number1, "equals", number2)

elif number1 >= number2:
    print (number1, "is greater than", number2)

else:
    print (number1, "is less than", number2)