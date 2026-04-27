#Sum of Three numbers
def num(x,y,z):
    return x+y+z
print(num(2,3,3))

# with input from user

input1=int (input("Enter the first  numbers : "))
input2=int (input("Enter the second numbers : "))
input3=int (input("Enter the third numbers : "))
def num(x,y,z):
    print(f"The sum of three number is : {x+y+z}")

num(input1,input2,input3)

#sum of three numbers with next format

input1=int (input("Enter the first  numbers : "))
input2=int (input("Enter the second numbers : "))
input3=int (input("Enter the third numbers : "))
def num(x,y,z):
    print("The sum of three number is : ",x+y+z)

num(input1,input2,input3)
