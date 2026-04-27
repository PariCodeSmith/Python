# print 2 table
input1=int (input("Enter your number: "))
def table (x):
    for i in range(1,11):

            print(f"{x}x{i}={x*i}")
table(input1)

# Name and age program
name=input("Enter your name : ")
age=int(input("your age : "))

def name_age(x,y):
    print (f" my name is  {x} and i am {y} years old")
name_age(name,age)