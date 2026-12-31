#print ("Hello World");


#Enter the name 
#print ("Abhishek"); print("hi")


'''we are checking code 
it is wrong or not 
to execute multiple lines of codes'''

#print("test"); print("hello py")

#print("This is demo of print", end="****    ")
#print("\n this", "is","demo","of","print",sep="-")

#print("House-" *5)

#print("5" * 6)

#name = "Abhishek"
#profession ="Py developer"
#experience = 5

#print("Hello,i am", name, ".i am a", profession, "professionally.  and i have around", experience,"years experience with it!")

'''x =5
print("x :",x)
print(type(x))
x ="Hello World"
print("x :",x)
print(type(x))
x = 20.5
print("x :",x)
print(type(x))
x = 1j
print("x :",x)
print(type(x))
x = ["apple", "banana", "cherry"]
print("x :",x)
print(type(x))
x = ("apple","banan","cherry")
print("x :",x)
print(type(x))
x = range(6)
print("x :",x)
print(type(x))
x = {"name" : "Abhi" , "age" : 30}
print("x :",x)
print(type(x))
x = {"apple", "banana", "cherry"}
print("x :",x)
print(type(x))
x = frozenset({"apple","banana","cherry"})
print("x :",x)
print(type(x))
x = True
print("x :",x)
print(type(x))
x = b"Hello"
print("x :",x)
print(type(x))
x = bytearray(5)
print("x :",x)
print(type(x))
x = memoryview(bytes(5))
print("x :",x)
print(type(x))
x = None
print("x :",x)
print(type(x))'''

#operator
'''x = 10
y = 15
z = x + y

print(x+y)
print(z)

z = x-y
print(z)
print(x-y)

z = y-x
print(z)
print(y-z)


z = x* y
print(z)
print(x*y)

z= x/y
print(z)
print(x/y)

z=y/x
print(z)
print(y/x)'''

'''x=10
y=14

print(x//y)

print(5%3)  #modules

print(2**3)'''

'''a= 10
b=15
print("a==b", a==b)
print("a<b", a<b)
print("a>b",a>b)
print("a<=b", a<=b)
print("a.=",a>=b)


a=10
b=12
c=14

print(a<b and b>a)
print(a<b or b<c)

print(a is 10)
print(a is 12)

print(a is not 10)
print(a is not 12)'''


#input function
#input function alway retunrs a string

'''name = input("please enter your name :")
print("hello", name)


x = input("enter first value")
y = input("enter second value")

z = int(x) + int(y)

print("sum", z)


x= input("first value:")
y = input("second value")

z = int(x) *  int(y) #multification

print(z) #print the output'''

'''print("2==2 :",2==2)
print("2==2. :",2==2.)

print("2==2.5:",2==2.5)

print('abc'== 'abc')

abc =2
print("abc" == abc)'''

#if else
'''age = 19

if age >= 18:
    print("eligible")

age = input("Enter age to check")
if age >=21:
    print("Eligible for marrige")'''

#Check the number is possitive or negative
'''number = int(input("Enter the number"))
if number  >=0:
    print("Number is possitive")
else :
    print("number is negative")'''

#check the number is even or add
'''number = int(input("Enter number: "))
if number%2==0:
    print("It is even")
else :
    print("it is odd")'''

'''marks = int(input("Enter the marks"))
if marks >= 40:
    print("Passed")
else :
    print("Failed")'''

'''number = int(input("enter the number:"))
if number >=0:
    print("possitive")
elif number <0:
    print("Negative")
else:
    print("Zero")'''

'''x = 20
y = 30

if x>y:
    print("x is larger")
else:
    print("y is larger")'''

#check number is divisible by 3 and 5

'''number = 30

if number/3==0:
    print("it is divisible by 3")
elif number/5==0:
    print("it is divisible by 5")
else:
    print("it is not divible by 3 and 5")'''

#check score with grade 
'''score = 54
if score>=90:
    print("Grade A")
elif score>75:
    print("Grade B")
elif score>50:
    print("Grade c")
else:
    print("Grade F")'''


#loop
'''num =1
while num <=10:
    print(num *5)
    num+=1'''

#write a number more than 5 from 1 to 10
'''num =1
while num  <=10:
    if num >5:
        print(num)
        num +=1'''

'''num =1
while num <=20:
    if num%3==0 :
        print(num)
    num +=1'''

'''num = 5
sum = 1
while num>=1:
    sum *=num
    num-= 1
print(sum)'''

'''Dry run  = running code without executing it 
num(>=1)        sum 
5                1
4                5
3                20
2                60
1                120
0                120

output = 120 
'''

#Write a Python program that:
'''1. Asks the user for their name.
2. Asks the user for their age.
3. Prints a message: "Hello <name>, you are <age> years old."
Use input() and print().'''
'''name = input("Enter your name :")
age  = int(input("Enter your age :"))

print("Hello", name, "youu are",age,"years old")'''


#Write a Python program that:
'''1. Takes two numbers a = 12, b = 5.
2. Prints: a + b, a - b, a * b, a / b, a % b, a ** b.
3. Also prints whether a is greater than b.'''
'''a=12
b=5
print("a+b :",a+b)
print("a-b :",a-b)
print("a*b :",a*b)
print("a/b :",a/b)
print("a%b :",a%b)
print("a**b :",a**b)

if a>b:
    print("a is greater than b")
else:
    print("a is less than b")'''

#Create a complete command-line expense tracker for three expenses. Use variables, 
# literals, input, arithmetic expressions, comments, correct indentation, and 
# suitable data types. Display the total and whether the total exceeds a user-defined budget.

#Take budget from the the user
'''budget = float(input("Enter your budget :")) #user defined budget

#Take three expenses from the user
xpense1 = float(input("Enter the first expense :"))
expense2 = float(input("Enter the second expense :"))
expense3 = float(input("Enter the third expense :"))

#Calculate total expense 
total = expense1+expense2+expense3

#Display the total
print("Total expense :", total) 

#whether the total exceeds a user-defined budget.
if total<=budget:
    print("within budget")
else:
    print("budget exceeded!")'''

#Create a program that accepts two values and demonstrates equality, inequality, greater-than, 
# less-than, identity, and membership operations using appropriate Python objects.
'''a= int(input("Enter first value"))
b= int()

   '''


#While loop
#write program usning while loop to print 1 to 5
'''num = 1
while num<=5:
    print(num)
    num+=1'''

#write program for print even number from 2 to 10
'''num =2 
while num <= 10:
    if num % 2 == 0:
        print(num)
    num+=1'''

#write a program to print odd number from 1 to 9 using while loop
'''num = 1
while num <= 9:
    if num % 2 ==1:
        print(num)
    num+=1'''

#write code to print number from 10 down to 1
'''num = 10
while num >= 1:
    print(num)
    num -= 1'''

#write code to calculate sum of number from 1 to 10
'''num =1
sum = 0
while num <= 10:
    sum+=num
    num+=1
    print(sum)'''

#write code to multifiaction of 5 from 1 to 40
'''num = 1
while num <= 10:
    print(num * 5)
    num +=1'''


    #reberse the number 76543
'''num = 76543
result =0
while num > 0:
    temp = num % 10
    result = result * 10
    result = result + temp
    num  = num // 10
print(result)'''

#for loop

'''for count in range(100):
    print(count)'''

'''for num in range(0,5):
    print(num)'''

'''for num in range(2,6):
    print(num)'''

#write a code from 1 to 5
'''for num in range(1,6):
    print(num)'''

#even number 1 to 10
'''for count in range(1,11):
    if count % 2==0:
        print(count)'''

#odd 
'''for count in range(1,10):
    if count % 2==1:
        print(count)'''

# down num10 to 1
'''for count in range(10,0,-1):
    print(count)'''

#sum 1 to 10
'''sum = 0
for count in range(1,10):
    sum += count
print(sum)'''

#multification 5 
'''for count in range(1,11):
    print(count * 5)'''

'''for count in range(1,11):
    print(f'5 x {count} = {5 * count}')'''

# 1 to 20 divisible 3
'''for count in range(1,20):
    if count % 3==0:
        print(count)'''

#factorial 5 
num =5
fac =1
'''for count in range(1,num):
    fac = fac * count
print(fac)'''

#break and continue
'''num = 1
while num <= 10:
    if num == 5:
        break
    else:
        print(num)
    num += 1'''

'''num = 1
while num <= 10:
    num += 1
    if num == 5:
        continue
    else:
        print(num)'''

#1 to 10 divisible by 7
'''num =1
while num <= 10:
    num +=1
    if num % 7 == 0:
        break
    else:
        print(num)'''

#1 to 10 skip even number 
'''num =1
while num <= 10:
    num += 1
    if num % 2 == 0:
        continue
    else:
        print(num)'''


#List 
'''numbers = []
numbers = [10,20,30,40,50]
print(numbers)

print(type(numbers))

print(f'first element :  {numbers[0]}')
print(f'second  element :  {numbers[1]}')
print(f'third element :  {numbers[2]}')
print(f'fourth element :  {numbers[3]}')
print(f'five element :  {numbers[4]}')

numbers[1]= 100
print(f'second element : {numbers[1]}')
print(numbers)

numbers[0] = numbers[2]
print(numbers)

print(len(numbers))'''

'''myList = ["one",2,2.5,True,False,[1,2,3]]
print(len(myList))
print(myList)
myList[0] =1
print(myList)
print(type(myList))

del myList[0]
print(len(myList))
print(myList)


print(myList[0])
print(myList[3])'''

'''del myList
print(myList)
print(myList[0])'''

'''print(myList[-1])
print(myList[-3])'''

'''list = [1,2,3,4,5]
print(list)
print(f'length  of list : {len(list)}')

list.append(6)
print(list)
print(len(list))

list.insert(0,0)
print(list)
print(f'length of list : {len(list)}')'''


#loop with list
'''list = [5,4,3,2,1]

for index in range(len(list)):
    print("Element :", list[index])

for index in range(len(list)):
    print(f'list[{index}] ->', list[index])'''

'''my_list = []

for conut in    range(1,11):
    my_list.append(conut)
print(my_list)


for index in range(len(my_list)):
    my_list[index] = my_list[index] + 10
print(my_list)'''

#swap the variables
a= 10
b= 20

#1 
'''b = a+b
a = b-a
b = b-a
print(a)
print(b)'''

#2
'''c = b
b= a
a = c
print(a)
print(b)'''

#3
'''b = a * b
a = b // a
b = b // a
print(a)
print(b)'''

'''a,b = b,a
print(a)
print(b)'''

#list sort (bobble sort)
'''list = [8,10,6,2,4]
for index1 in range(len(list)-1):
    for index in range(len(list)-1):
        if list[index] > list[index+1]:
            list[index], list[index+1] = list[index+1] , list[index]

print(list)'''

'''count = 0
list = [8,10,6,2,4]
for index1 in range(len(list)- 1):
    for index in range(len(list)- (index1+1)):
        count +=1
        if list[index] > list[index+1]:
            list[index], list[index+1] = list[index+1] , list[index]

print(list)
print("loop ran :", count,"times")'''

#list = [8,10,6,2,4]
'''list  = [2,4,6,8,10]

count=0
swapped = True
for index1 in range(len(list)- 1):
    swapped = False
    for index in range(len(list)- (index1+1)):
        count +=1
        if list[index] > list[index+1]:
            list[index], list[index+1] = list[index+1] , list[index]
        if swapped == False:
            break  

print(list)
print("loop ran :", count,"times")'''

#using while loop 

'''list = [2,4,6,8,10]

swapped = True
count = 0
while swapped:
    swapped  = False
    for index in range(len(list)-1):
        count +=1
        if list[index] > list[index +1]:
            swapped = True
            list[index], list[index +1] = list[index +1], list[index]
print(list)
print(count)'''

#practice for loop 
#Write a program to print even numbers from 2 to 10 using a for loop.
'''for count in range(2,11,2):
    print(count)'''
'''for count in range(2,11):
    if count % 2 == 0:
        print(count)'''

#print odd number from 1 to 9
'''for count in range(1,10,2):
    print(count)'''
'''for count in range(1,10):
    if count % 2 != 0:
        print(count)'''

#print the number from 10 down to 1
'''for count in range(10,1,-1):
    print(count)'''

#print sum of number from 1 to 10
'''total = 0
for count in range(1,11):
    total = total + count
    
print("Total : ",total)'''

#print the number of multiplification of 5 
'''num = 5
for count in range(1,11):
    print(count * 5)'''

#Write a program to print each item from the list ["Apple", "Banana", "Mango"].

'''list = ["Apple", "Banana", "Mango"]
for list in list:
    print(list)'''

'''list = ["Apple","Banana","Mango","Orange"]
for list in list:
    #print(list)
    print(len(list))'''

'''list = ["Apple","Banana","Mango","Orange"]
for list in list:
    print(len(list))'''

#Write a program to print each character of the string "Python" using a for loop.
'''text = "python"
for char in text:
    print(char)'''

#print the number from 1 to 20 which are  divisible by 3 
'''for count in range(1,21):
    if count % 3 ==0:
        print(count)'''

#write a prograame to find factorial of 5 using for loop
'''fac = 1
for count in range(1,6):
    fac = fac * count
    print(fac)'''

#write programme to ptint only possitive numbers [-3, 5, -1, 8, 0, 4].
'''list = [-3, 5, -1, 8, 0, 4]
for index in list:
    if index > 0:
        print(index)'''

#Write a program to print numbers from 1 to 10 but skip multiples of 3 using continue.
'''for index in range(1,11):
    if index % 3 == 0:
        continue
    print(index)'''

#Write a program to calculate the average of [70, 80, 90, 60, 100] using a for loop.
'''list = [70,80,60,90,100]
total =0
for index in range(len(list)):
    #print(index)
    total = total + list[index]
average = total / len(list)
print(average)'''

#Write a program to print numbers from 1 to 10 and stop the loop when the number reaches 6 using break.
'''for index in range(1,11):
    if index == 6:
        break
    print(index)'''

#Write a program to print numbers from 1 to 10 but skip number 5 using continue.
'''for index in range(1,11):
    if index == 5:
        continue
    print(index)'''

#Write a program to print numbers from 1 to 10, skipping all even numbers.
'''for index in range(1,11):'''

#write aprogramme to print num from 10 down 1 only odd nunber 
'''for index in range(10,0,-1):
    if index % 2 !=0:
        print(index)'''


#list operations 
'''list_1 =[1]
list_2 =list_1
list_1[0]=2

print(list_2)'''


#slice opration
'''my_list = [10,8,6,4,2]
new_list = my_list[1:4]
print(new_list)

new_list = my_list[0:]
print(new_list)

list = []
for index in range(0,500):
    list.append(index+1)

    #175-450
myNewList = list[174 : 450]
print(myNewList)'''

'''my_list = [10,8,6,2,4]
print("21 in my list", 21 in my_list)

my_list1 = my_list[:]

my_list1[2] = 18
print("18 in list", 18 in my_list1)
print("20 in list", 20 in my_list1)'''


'''row = []
for i in range(8):
    row.append("white_pawn")
print(row)
print(len(row))'''


#list comprehnsion
'''row = ["white_pawn1" for i in range(8)]
print(row)
print(len(row))'''

'''squares = [x ** 2 for x in range(10)]
print(squares)

squares = [x ** 2 for x in range(1,11)]
print(squares)'''

'''twos = [2 ** i for i in range(8)]
print(twos)'''

'''evenNumber = [x for x in range(1,11) if x % 2 == 0]
print(evenNumber)'''

'''squares = [ x** 2 for x in range(0,9)]
print(squares)'''


#print the odd number from the list 
'''numbers  = [1, 2, 4, 9,8, 16, 32,33, 64, 128]
oddNumber = [x for x in numbers if x % 2 != 0]
print(oddNumber)'''






#Two dimension array 
'''board= []
for i in range(8):
    row = ["Empty" for i in range(8)]
    board.append(row)

#print(board)

board[0][0]  = "Rooks"
board[0][7]  = "Rooks"
board[7][0]  = "Rooks"
board[7][7]  = "Rooks"

print(board)

board[0][1] = "knight"
board[0][6]  = "Rooks"
board[7][1]  = "Rooks"
board[7][6]  = "Rooks"'''

#temps = [[0.0 for h in range(24)] for d in range(31)]
#print(temps)

'''temps = [[h for h in range(24)] for d in range(31)]
#print(temps)
sum = 0
for i in range(len(temps)):
    sum += temps[i][11]
average = sum / len(temps)
print(average)

greater = -9999999999
for row in range(len(temps)):
    for col in range(24):
        if greater < temps[row][col]:
            greater = temps[row][col]
print("greater :", greater)'''


#Function  -------------------

'''def message():
    print("Enter the value :")'''


#print("Starting now")
#message()
#print("Completed now")

#print("Enter the value")
#message()
#a = int(input())

#print("Enter the value")
#message()
#b = int(input())

#print("Enter the value")
#message()
#c = int(input())


'''def greet(name):  #parameterised function
    print("Hello", name)

name  = input("Enter your name :")
greet(name)         #Argumented function invocation'''


'''def greetWithdetails(firstName, roll):
    print("Hello RollNumber", roll, " ",firstName)

name = input("Enter your name :")
roll = int(input("Enter your roll number :"))
greetWithdetails(name,roll)
greetWithdetails(roll,name)'''

'''def message(what, number):
    print("Enter", what, "number",number)


message("telephone",11)
message("price",5)
message("number",number)'''


'''def message(what, number):
    print("Enter", what, "number",number)

#def message(number,what,xyz):
    #print("enter",what,"number",number)

message("telephone", 11)
message("price",5)
message("number", "number")

message(number=11,what="telephone")
#message(number=11,what="telephone",xyz="xyz")'''

'''def adding(a,b,c):
    print(a,"+", b,"+",c,"=",a+b+c)

adding(1,2,3)
adding(c=1,b=2,a=3)
adding(3,c=1,b=2)
#adding(a=3,1,c=2)'''


'''def happy_new_year():
    print("Three")
    print("Two")
    print("One")
    return
    print("Four")

happy_new_year()

def greet(wishes = True ):
    print(1)
    print(2)
    print(3)
    if not wishes:
        return
    print("Happy new years")

greet(False)'''

'''def sum(a,b):
    return a+b

result = sum(11,32)
print(result)'''

'''def sum(a,b,c,d,e):
    return [a+5,b+5,c+5,d+10,e]

result = sum(11,32,55,90,1)
print(result[0])
print(result[1])
print(result[2])

print(result[3])

print(result[4])'''

'''value = None
if value is None:
    print("Sorry, you don't carry any number")
print(type(None))
print(type(value))


def hello(check):
    if check is True:
        return

result = hello(False)
print(result)

result = hello(True)
print(result)

def strange_function(n):
    if (n % 2 ==0):
        return True

print(strange_function(2))
print(strange_function(1))
'''

'''def strange_list_fun(n):
    strange_list = []
    for i in range(0,n):
        strange_list.insert(0,i)
    return strange_list
print(strange_list_fun(5))'''

'''def greet():
    print("Hello,Python!")

greet()'''

'''def welcome(name):
    print("welcome you",name)

welcome("Abhishek")

def multiple(a,b):
    return a*b

result= multiple(4,5)
print(result)

def square(number):
    return number * number

out = square(2)
print(out)


def even(number):
    if number % 2 ==0:
        return "Even"

check = even(32)
print(check)'''

#scope
'''def scope_test():
    x = 123
scope_test()

def my_function():
    print("Do I know that variable?", var)
var = 1
my_function()
print(var)


var =2
def mult_by_var(x):
    return x * var
print(mult_by_var(7))

var = 7
def mult(x):
    var = 5
    return x * var
print(mult(7))'''

'''def my_function():
    global var
    var = 2
    print("Do I know that variable?", var)

var = 1
my_function()
print(var)'''

'''var = 2
print(var)

def return_var():
    global var 
    var = 5
    return var
print(return_var())
print(var)'''

'''def my_funtion(n):
    print("I got",n)
    n +=1
    print("I have", n)
var = 1
my_funtion(var)
print(var)'''


'''def my_function(my_list_1):
    print("print #1",my_list_1)
    print("print #2", my_list_2)
    my_list_1 = [0,1]
    print("print #3", my_list_1)
    print("print #4", my_list_2)

my_list_2 = [2,3]
my_funtion(my_list_2)
print("print #5", my_list_2)'''

'''def my_function(my_list_1):
    print("print #1", my_list_1)
    print("print #2", my_list_2)
    #my_list_1 = [0,1]  #new list created locally
    my_list_1.append(5)
    print("print #3", my_list_1)
    print("print #4", my_list_2)
    del my_list_1[0]
    print("print #5", my_list_1)
    print("print #6", my_list_2)

my_list_2 = [2,3]
my_function(my_list_2)
print("print #7", my_list_2)'''

'''tuple_1 = (1,2,3,4,8)
print("tuple_1", tuple_1)
print("Type of tuple_1", type(tuple_1))

tuple_2 = 1.,.5,.25,.125
print("tuple_2:",tuple_2)
print("type of tuple_2", type(tuple_2))
tuple_3 = 1,2,3,4,5
print("tuple_3",tuple_3)
print("Type of tuple_3",type(tuple_3))'''

#tuple operations
'''my_tuple = (1,10,100,1000)
#my_tuple.append(10000)
#del my_tuple[0]
#my_tuple[1] = -10
print(my_tuple[0])
print(my_tuple[1])
print(my_tuple[2])'''

'''my_tuple = (1,10,100,1000)
my_tuple1 =(10000,100000)
my_tuple2 = my_tuple + my_tuple1 
print(my_tuple2)
print("Length of my_typle2:", len(my_tuple2))

my_tuple2 = my_tuple2 + (12,)
print(my_tuple2)
print("Length of my_tuple2", len(my_tuple2))''' 

'''list = [1,2]
print(list * 5)

my_tuple = (1,10,100,1000)
print(my_tuple * 3)

check = 100 in my_tuple
print(check)

check = 200 in my_tuple
print(check)


check = 100 not in my_tuple
print(check)
'''

'''tuple = (1,2,3,4,5)
for index in range(0,len(tuple)):
    print(tuple[index])

print("--------------")

for ele in tuple:
    print(ele)'''

'''my_tuple = tuple((1,2, "string"))
print(my_tuple)
my_list =[2,4,6]
print(my_list)
print(type(my_list))
tup = tuple(my_list)
print(tup)
print(type(tup))'''

'''var = 123

t1 = (1,)
t2 = (2,)
t3 = (3,var)

t1,t2,t3 = t2,t3,t1

print(t1,t2,t3)'''

#dictionary 

'''dict = {
     "a":"AA",
     "a":"A",
     "b" :"B"
}

print(dict)
print(len(dict))
print(type(dict))'''

# phone_number = {'boss': 738383938,
#                 'suzy': 93983983893}

# empty_dictionary = {}

#print(phone_number['boss'])
#print(phone_number['suzy'])

# dictionary = {'cat': "chat",
#               "dog": "chien",
#               "horse": 'cheval'}

#words = dictionary.keys()
#words = ['cat','lion','hourse','dog']
'''for word in words:
    if word in dictionary:
        print(word,dictionary[word])
    else:
        print(word,"is not in dictionary")

print(words)
print(dictionary.keys())'''

# dictionary = {
#                "cat": "chat",
#                "dog" :"chien",
#                "horse": "cheval"
# }
#print(dictionary.items())

# for item in dictionary.items():
#     print(item[0],":",item[1])

# print(dictionary.values())

# for value in dictionary.values():
#     print(value)


#Copy method 
# dictionary = {
#                "cat": "chat",
#                "dog" :"chien",
#                "horse": "cheval"
# }

# dictionary1 = dictionary
# print("dictionary", dictionary)
# print("dictionary1",dictionary1)

# dictionary["cat"] = "CAT"

# print("dictionary:",dictionary)
# print("dictionary1:",dictionary1)

# dictionary1 = dictionary.copy()
# dictionary["cat"] = "CATTTT"

# print("dictionary:",dictionary)
# print("dictionary1:",dictionary1)

# dictionary = {
#                "cat": "chat",
#                "dog" :"chien",
#                "horse": "cheval"
# }

# #change value 
# dictionary["cat"] = "123"
# print(dictionary)
# dictionary["parrot"] = "456"
# print(dictionary)

# #delete
# del dictionary["cat"], dictionary["dog"]
# print(dictionary)

# #create new dictionary
# pol_eng_dictionary = {"kwiat":"flower"}
# pol_eng_dictionary.update({"gleba":"soil"})
# print(pol_eng_dictionary)
# pol_eng_dictionary.popitem()
# print(pol_eng_dictionary)

# pol_eng_dictionary = {
#   "zamek" : "castle",
#   "woda" :"water",
#   "gleba": "soil"
# }

# for key,value in pol_eng_dictionary.items():
#     print("Pol/Eng ->",key,":",value)

# if "castle" in pol_eng_dictionary:
#     print("Yes")
# else:
#     print("No")

# pol_eng_dictionary.clear()
# print(pol_eng_dictionary)

# def my_function():
#     global var
#     var = 2
#     print("Do i know that variable",var)

# var = 1

# my_function()
# print(var)

# name = input("Enter name : ")
# mark = float(input("Enter mark :"))
# a = {}

# while name:
#      if name in a:
#          a[name]+= float(mark,)
#          float(mark,) += mark
#          a[name] = float(mark)
#      else :
#          mark = float(mark,)
#      name =input("Enter name : ")
#      if name :
#         mark = float(input("Enter mark:"))



# for key,value in name.item():
#     print(name," ", avg/len(value))

# name = input("Enter name : ")
# marks = float(input("Enter makrs : "))
# a = {}

# while name:
#     if name in a:
#         a[name] += float((marks,))
#     else:
#         a.update({name : (marks,)})
#     name = input("Enter name : ")
#     marks = float(input("Enter marks : "))

    # if name in a:
    #     total = a[name]
    #     total += marks
    #     a[name] = (total,)
    # else:
    #     a[name] = (mark,)

    # name = input("Enter name : ")


    # for key, value in a.items():
    #     total, count = value
    #     avg = total / count
    #     print(key, "Average:", avg)

# name = input("Enter name : ")
# a = {}

# while name:
#     marks = float(input("Enter marks : "))

#     if name in a:
#         a[name] += (marks,)
#     else:   
#         a.update({name: (marks,)})

#     name = input("Enter name : ")

# for key, value in a.items():
#     avg = sum(value) / len(value)
#     print(key, "Average:", avg)

# i = 1
# while i >= 100:
#     number = int(input("Enter the number :"))

#     if i == number:
#         break
#     elif i < number:
#         print("Too low")
#     else :
#         i > number
#         print("Too high")

# import random
# secret = random.randint(1,100)
# print("I am thinking about a number between 1-100, can you guess it")
# attemts = 0
# print("1")
# while True:
#     text = input("Enter your guess: ")
#     if text.isdigit():
#         guess = int(text)
#     else :
#         print("Please enter a whole number between 1-100!")
#         continue
#     print("2")
#     attemts += 1
#     print("3")
#     if guess == secret:
#         print(f"correct! you guessed it in {attemts} attempts!")
#         print("4")
#         break
#     elif guess < secret:
#         print("Too Low! Try again.....")
#         print("5")
#     else :
#         print("Too High! Try again....")

# try :
#     num = 10/2
# except:
#     print("Exception raised")
# else :
#     print("This is else")
# finally:
#     print("This is finally")

# try :
#      num = 10/5
#      if num == 2:
#           raise AttributeError
# except AttributeError:
#      print("Attribute Error")
# except:
#      print("Exception raised")
# else :
#      print("This is else")
# finally:
#      print("This is finally")

#------------------modules--------------------------------
# import math
# print(math.sin(math.pi/2))

# import math

# def sin(x):
#     if 2 * x == pi:
#         return 0.99999999
#     else :
#         return None

# pi = 3.14
# print(sin(pi/2))

# print(math.sin(math.pi/2))

# from math import sin,pi

# print(sin(pi/2))
# #new sin and pi are going to be defined now
# def sin(x):
#     if 2 * x == pi:
#         return 0.99999999
#     else :
#         return None

# pi = 3.14
# print(sin(pi/2))

# import math as mathemetics
# print(mathemetics.pi)
# print(mathemetics.sin(mathemetics.pi/2))


# from math import pi as PI, sin as sine
# print(sine(PI/2))

# import math

# for name in dir(math):
#     print(name)


# from math import pi,radians,degrees,sin,cos,tan,asin
# ad = 90
# ar = radians(ad)
# ad = degrees(ar)
# print(ad == 90.)
# print(ar == pi / 2.)
# print(sin(ar) / cos (ar) == tan(ar))
# print(asin(sin(ar)) == ar)

#--------------------------------------------------
#Calculator App :

# def options():
#     print("Welcome to Calculator app :")
#     print("Please choose an options below :")
#     print("1. Addition")
#     print("2. Subtract")
#     print("3. Multification")
#     print("4. Devision")
#     print("5. Average")
#     print("6. Exit")

# #     choose = int(input("Please Enter option :"))
# #     return choose

# # choose = options()



# #Addition
# def addition_number():
#         total = 0
#         while True:
#              num = int(input("Enter number (-1 to stop :) : "))

#              if num == -1:
#                   break
             
#              total +=num
#         print("==========================")
#         print(f"Sum of all numbers : {total}")
#         print("==========================")
             
#         # first_number = int(input("Enter first number for Addition :"))
#         # second_number = int(input("Enter second number for Addition:"))
#         # add_number = first_number + second_number
#         # print("==========================")
#         # print(f"Total : {add_number}")
#         # print("==========================")



# #Subtract 
# def subtract_number():
#         first_number = int(input("Enter first number for Subtract :"))
#         second_number = int(input("Enter second number for Subtract:"))
#         sub_number = first_number - second_number
#         print("==========================")
#         print(f"Subtract : {sub_number}")
#         print("==========================")

# #Multification
# def multification_number():
#        multiply = 1
#        while True:
#             num = int(input("Enter number (-1 to stop) : "))
#             if num == -1:
#                  break
#             multiply *= num
#        print("==========================")
#        print(f"Multiply of all numbers : {multiply}")
#        print("==========================")
            
#     #    first_number = int(input("Enter first number for multification :"))
#     #    second_number = int(input("Enter second number for multification:"))
#     #    multiple_number = first_number * second_number
#     #    print("==========================")
#     #    print(f"Multification : {multiple_number}")
#     #    print("==========================")

# #Division
# def division_number():
#        first_number = int(input("Enter first number for division :"))
#        second_number = int(input("Enter second number for devision:"))
#        div_number = first_number / second_number
#        print("==========================")
#        print(f"Division : {div_number}")
#        print("==========================")


# #Average 
# def check_average():
#        count = 0
#        total = 0
#        while True:
#              num = int(input("Enter number (-1 to stop) : "))
#              if num == -1:
#                   break
#              total += num
#              count += 1
#        average = total / count
#        print("==========================")
#        print(f"Average of all numbers : {average}")
#        print("==========================")
             
#     #    first_number = int(input("Enter first number for average :"))
#     #    second_number = int(input("Enter second number for average:"))
#     #    avg_number = (first_number + second_number) / 2
#     #    print("==========================")
#     #    print(f"Average Number : {avg_number}")
#     #    print("==========================")

# #Exit
# # def exit():
# #        print("==========================")
# #        print("Thank you !")
# #        print("==========================")

       
        

# while True:
#     options()
#     choice = int(input("Enter your choice :"))
#     if choice == 1:
#        addition_number()
#     elif choice == 2:
#        subtract_number()
#     elif choice == 3:
#        multification_number()
#     elif choice == 4:
#        division_number()
#     elif choice == 5:
#        check_average()
#     elif choice == 6:
#         break
#     else : 
#          print("==========================")
#          print("You have entered invalid option!")
#          print("==========================")
         
# from random import random

# for count in range(5):
#     print(random())

# for count in range(5):
#     print(random() * 100)
    

# from random import random,seed
# seed(0)
# for i in range(5):
#     print(random() * 100)

# from random import randrange,randint
# print(randrange(11),end=' ')  #11 is excluded
# print(randrange(0,11),end=' ') #11 is excluded
# print(randrange(0,11,2),end=' ') #11 is excluded
# print(randint(0,11)) #11 is excluded

# from random import choice,sample,seed
# my_list = [1,2,3,4,5,6,7,8,9,10]
# #seed(0)
# print(choice(my_list))
# print(sample(my_list,5))
# print(sample(my_list,10))

# from platform import platform,machine,processor,system,version
# print(platform())
# print(platform(1))
# print(platform(0,1))
# print(machine())
# print(processor())
# print(system())
# print(version())

# from platform import python_implementation,python_version_tuple
# print(python_implementation())
# print(python_version_tuple)

# for atr in python_version_tuple():
#     print(atr,end="")
#     print(".",end="")

# for i in range(1,4):
#     for j in range(1,4):
#         print(i,j)
    
# Number Guessing Game
# Situation: Create a guessing game.
# Requirements:
# - Store a secret number (1–50).
# - Give the user 5 attempts.
# - Display "Too High" or "Too Low".
# - Display success if guessed correctly.
# - Display the correct number if all attempts fail.
# Concepts: Random module, loops, conditions.
# import random
# num = random.randint(1,50)
# attempts = 0
# while attempts < 5:
#     secret_number = int(input("Enter number : "))
#     attempts += 1
#     print("you have attempted 5 times!")
#     if secret_number > num:
#         print("Too high")
    
#     elif secret_number < num:
#         print("Too low")
#     elif secret_number == num:
#         print("succes")
#         break

# class MyFirstClass:
#     pass

# myFirstClassobj = MyFirstClass()
# print("myFirstClassobj : ", myFirstClassobj)
# print("type(myFirstClassobj) ", type(myFirstClassobj))

#Most important 
#------********---------------
# () calls the constructor of the class
# MyFirstClass - tells, which data type's object should be created
# MyFirstClass() - collectovely creates a object and stores on a mememory address
# = The memory address is given to the variable on left using assignment operator
# myFirstClassObj is the variable sotring the object location, so this can be called as
# an object now.
#------********---------------

# stack = []
# def push(v1):
#     stack.append(v1)
# def pop():
#     val = stack[-1]
#     del stack[-1]
#     return val

# push(3)
# print(stack)
# push(2)
# print(stack)
# push(1)
# print(stack)
# print(pop())
# print(stack)
# print(pop())
# print(stack)
# print(pop())
# print(stack)

#=============================================================================
#=========================Class=============================================
# class Stack:
#     def __init__(self):
#         print("This is constructor from stack!")
#         pass

# print("-------------------")
# stackobj = Stack()
# print("-------------------")

#try again later one more 
# class Stack:
#     def__init__(self):
#         print("This is constructor from stack!")
#         self.stack_list = []


# stack = Stack()
# print(stack.stck_list)
# print("Length of stack : ", len(stack.stack_lit))

# class Stack:
#     def __init__(self):
#         print("This is constructor from stack!")
#         self.stack_list = []

#     def push(self,item):
#         self.stack_list.append(item)

#     def pop(self):
#         deleted = self.stack_list[-1]
#         del self.stack_list[-1]
#         return deleted
#     def print(self):
#         print(f"stack : {self.stack_list} Length : {len(self.stack_list)}")

# stack = Stack()
# # print(stack.stack_list)
# # print(len(stack.stack_list))
# stack.print()


# stack.push(10)
# stack.push(20)
# stack.push(30)
# # print(stack.stack_list)
# # print(len(stack.stack_list))
# stack.print()

# val = stack.pop()
# # print(stack.stack_list)
# # print(len(stack.stack_list))
# stack.print


# stack1 = Stack()
# stack1.push(stack.pop())
# # print(stack1.stack_list)
# # print("Length of stack ", len(stack1.stack_list))
# stack.print()

# # print(stack.stack_list)
# # print("length of list",len(stack.stack_list))
# stack.print()


# class Addingstack(Stack):
#     def __init__(self):
#         super().__init__()
#         self.__sum = 0

#     def gotSum(self):
#         return self.__sum

#     def push(self, item):
#         self.__sum += item
#         return super().push(item)

#     def pop(self):
#         item = self.stack_list[-1]
#         self.__sum -= item
#         return super().pop()
    
# newAddingStackobj = Addingstack()
# newAddingStackobj.push(100)
# newAddingStackobj.push(200)
# newAddingStackobj.push(300)
# newAddingStackobj.print()
# print(newAddingStackobj.gotSum())
# newAddingStackobj.pop()
# newAddingStackobj.print()
# print(newAddingStackobj.gotSum())

# newAddingStackobj.a = 20

# print(f"newAddingStackobj.a: {newAddingStackobj.a}")
# # del newAddingStackobj.a
# # print(f"newAddingStackobj.a: {newAddingStackobj.a}")

# newAddingStackobj.a = 40
# print(f"newAddingStackobj.a: {newAddingStackobj.a}")

# print("obj__dict__ : ", newAddingStackobj.__dict__)


# class student:
#     __count = 0
#     def __init__(self,name= "",age=0):
#         if name == "":
#             name = "EmptyName"
#         student.__count += 1
#         self.name = name
#         self.age = age

#     def print(self):
#         print(f"Name : {self.name}, Age : {self.age}")


# ankit = student("Ankit",20)
# # ankit.name = "Ankit"
# # ankit.age = 20


# # print(ankit.__dict__)
# print(f"Studnet created: {ankit._student__count}")

# abhishek = student("Abhishek",21)
# # abhishek.name = "Abhishek"
# # abhishek.age = 21

# print(abhishek.__dict__)
# print(f"Studnet created: {abhishek._student__count}")
# print(student.__dict__)

# mayur = student()
# print(mayur.__dict__)


# class student:
#     __count = 0
#     def __init__(self,name= "",age=0):
#         # if name == "":
#         #     name = "EmptyName"
#         student.__count += 1
#         self.name = name
#         self.age = age

#     def print(self):
#         print(f"Name : {self.name}, Age : {self.age}")


# ankit = student("Ankit",20)
# ankit.name = "Ankit"
# ankit.age = 20


# print(ankit.__dict__)
# print(f"Studnet created: {ankit._student__count}")

# abhishek = student("Abhishek",21)
# # abhishek.name = "Abhishek"
# # abhishek.age = 21

# print(abhishek.__dict__)
# print(f"Studnet created: {abhishek._student__count}")
# print(student.__dict__)
# try :
#     mayur = student()
#     print(mayur.__dict__)
# except :
#     print("The mayur objet is not created yet!")


# #hashattr
# print("Is name existing in ankit object",hasattr(ankit,"name"))

# if hasattr(ankit,"name"):
#     print("Name : ",ankit.name)
# else :
#     print("Name does not exist for ankit!")

# if hasattr(ankit,"abc"):
#     print("Name : ",ankit.name)
# else :
#     print("Name does not exist for ankit!")
    
# class myclass:
#     def __init__(self):
#         self.a = 0


#     def method(self,b):
#         print("Method is executed for a ", self.a)
#         self.b = b
#         print("b",self.b)
#         self.a = self.a + self.b
#         print("a",self.a)
#         self.second_method()

#     def second_method(self):
#         print("From second method!")

#     def visible(self):
#         print("visible!")
#     def __hidden(self):
#         print("hidden!")


# obj = myclass()
# obj.a = 10
# obj.method(1)
# obj

# obj1 = myclass()
# obj1.a = 1000
# obj.method(2)

# obj.visible()

# print(obj.__module__)
# print(myclass.__module__)

# try:
#     obj.__hidden()
# except :
#     print("Failed to call hidden method")
# finally:
#     obj._myclass.__hidden()

# print(obj.__dict__)
# print(  myclass.__dict__)

# print(myclass.__name__)
# print(type(obj).__name__)

# class SuperOne:
#     pass
# class SuperTwo:
#     pass

# class Sub(SuperOne,SuperTwo):
#     pass

# print(SuperOne.__bases__)
# print(SuperTwo.__bases__)
# print(Sub.__base__)


# def printBases(cls):
#     print('(',end=" ")
#     for x in cls.__bases__:
#         print(x.__name__,end=" ")
#     print(')')

# printBases(SuperOne)
# printBases(SuperTwo)
# printBases(Sub)

# class Myclass:
#     pass
# obj = Myclass()
# obj.a = 1
# obj.b = 2
# obj.i = 3
# obj.ireal = 3.5
# obj.integer = 4
# obj.z = 5

# def incIntsI(obj):
#     for name in obj.__dict__.keys():
#         if name.startswith('i'):
#             val = getattr(obj,name)
#             if isinstance(val,int):
#                 setattr(obj,name,val + 1)
#print("",obj.__dict__.keys())
# print(obj.__dict__)
# incIntsI(obj)
# print(obj.__dict__)

# class Star:
#     def __init__(self,name,galaxy):
#         self.name = name
#         self.galaxy = galaxy

#     def __str__(self):
#         return f"Name : {self.name}, Galaxy : {self.galaxy}"

# myStar = Star("sun", "Milky way")
# print(myStar)  

class  Vehicle:
    pass
class LandVehicle(Vehicle):
    pass
class TrackedVehicle(LandVehicle):
    pass

# for cls1 in [Vehicle,LandVehicle,TrackedVehicle]:
#     for cls2 in [Vehicle,LandVehicle,TrackedVehicle]:
#         print(issubclass(cls1,cls2), end=" ")
#     print()

# my_vihcle = Vehicle()
# my_land_vehicle = LandVehicle()
# my_tracked_vehicle = TrackedVehicle()

# for obj in [my_vihcle,my_land_vehicle,my_tracked_vehicle]:
#     for cls in [Vehicle,LandVehicle,TrackedVehicle]:
#         print(isinstance(obj,cls), end="\t")
#     print()

class SampleClass:
    def __init__(self,val):
        self.val = val

object_1  = SampleClass(0)
object_2  = SampleClass(2)

object_3 = object_1

object_3 = object_1

object_3.val += 1

# print(object_1 is object_2)
# print(object_2 is object_3)
# print(object_3 is object_1)

# print(object_1.val,object_2.val,object_3.val)

# string_1 = "Mary had a little"
# string_2 =  "Mary had a littlen lamb"
# string_1 += "lamb"
# print(string_1 == string_2,string_1 is string_2)

# class Vehicle:
#     def __init__(self):
#         self.type = " "
#         self.registration = ""

# class LandVehicle(Vehicle):
#     def __init__(self):
#         super().__init__()
#         self.wheelNumber = 0

# car = LandVehicle()

# class Vehicle:
#     def __init__(self):
#         self.type = ""
#         self.registration = ""

#     def __str__(self):
#         return f"Type: {self.type},Registration: {self.registration}"

# class Landvehicle(Vehicle):
#     def __init__(self):
#         Vehicle.__init__(self)
#         self.wheelNumber  = 0

#     def __str__(self):
#         return super().__str__()+f"Wheels: {self.wheelNumber}!"

# car = Landvehicle()
# car.type = "Road"
# car.registration = "xdfi88899"
# car.wheelNumber = 4

# print(car)

# class Level1:
#     variable_1 = 100
#     def __init__(self):
#         self.var_1 = 101
#     def fun_1(self):
#         return 102

# class Level2(Level1):
#     variable_2 = 200
#     def __init__(self):
#         super().__init__()
#         self.var_2 = 201
#     def fun_2(self):
#         return 202

# class Level3(Level2):
#     variable_3 = 300
#     def __init__(self):
#         super().__init__()
#         self.var_3 = 301
#     def fun_3(self):
#         return 302

# obj = Level3()
# print(obj.variable_1,obj.var_1,obj.fun_1)
# print(obj.variable_2,obj.var_2,obj.fun_2)
# print(obj.variable_3,obj.var_3,obj.fun_3)

# class SuperA:
#     var_a = 10
#     def fun_a(self):
#         return 11

# class SuperB:
#     var_b = 20
#     def fun_b(self):
#         return 21
# class Sub(SuperA,SuperB):
#     pass

# obj = Sub()
# print(obj.var_a,obj.fun_a())
# print(obj.var_b,obj.fun_b())

# #overriding 
# class Level1:
#     var = 100
#     def fun(self):
#         return 101

# class Level2(Level1):
#     var = 200
#     def fun(self):
#         return 201
# class Level3(Level2):
#     pass
# obj = Level3()
# print(obj.var,obj.fun())

# class Left:
#     var = "L"
#     var_left = "LL"
#     def fun(self):
#         return "Left"
# class Right:
#     var = "R"
#     var_right = "RR"
#     def fun(self):
#         return "Right"
# class Sub(Left,Right):
#     pass
# obj1 = Sub()
# print(obj1.var,obj1.var_left,obj1.var_right,obj1.fun())

# class One:
#     def do_it(self):
#         print("do_it from One")

#     def doanything(self):
#         self.do_it()

# class Two(One):
#     def do_it(self):
#         print("do_it from Two")

# one = One()
# two = Two()
# one.doanything()
# two.doanything

# import time
# class Tracks:
#     def change_direction(self,left,on):
#         print("tracks : ",left,on)

# class Wheels:
#     def change_direction(slef,left,on):
#         print("wheels: ",left,on)

# class Vehicle:
#     def __init__(self,controller):
#         self.controller = controller
#     def turn(self,left):
#         self.controller.chage_direction(left,True)
#         time.self(0.25)
#         self.controller.change_direction(left,False)

# wheeled = Vehicle(Wheels())
# tracked = Vehicle(Tracks()) 
# wheeled.turn(True)
# tracked.turn(False)       

# class Top:
#     def m_top(self):
#         print("top")
# class Middle(Top):
#     def m_middle(self):
#         print("middle")

# class Bottom(Top,Middle):
#     def m_bottom(self):
#         print("bottom")

# class Top:
#     def m_top(self):
#         print("top")

# class Middle_Left(Top):
#     def m_middle(self):
#         print("middle_left")

# class Middle_Right(Top):
#     def m_middle(self):
#         print("middle_right")

# class Bottom(Middle_Left,Middle_Right):
#     def m_bottom(self):
#         print("bottom")

# object = Bottom()
# object.m_bottom()
# object.m_middle()

# object.m_top()

# def reciprocol(n):
#     try :
#         n = 1/n
#     except ZeroDivisionError:
#         print("Divion failed")
#         n = None
#     else :
#         print("Everything want fine")
#     finally:
#         print("It is time to say goodbye")
#     return n

# print(reciprocol(2))
# print(reciprocol(0))

# try:
#     i = int("Hello")
# except Exception as e:
#     print(e)
#     print(e.__str__())

# def print_exception_tree(thisclass,nest = 0):
#     if nest > 1:
#         print("  |" * (nest - 1),end="")
#     if nest > 0:
#         print("  +----",end = "")
#     print(thisclass.__name__)
#     for subclass in thisclass.__subclass__():
#         print_exception_tree(subclass,nest + 1)
# # print_exception_tree(BaseException)

# def print_args(args):
#     lng = len(args)
#     if len == 0:
#         print("-")
#     elif len == 1:
#         print(args[0])
#     else:
#         print(str(args))

# try:
#     raise Exception
# except Exception as e:
#     print(e,e.__str__(),sep=' : ',end=' : ')
#     print_args(e.args)
# try:
#     raise Exception("my exception")
# except Exception as e:
#     print(e,e.__str__(),sep=' : ',end=' : ')
#     print_args(e.args)
# try:
#     raise Exception("my","exception")
# except Exception as e:
#     print(e,e.__str__(),sep=' : ',end=' : ')
#     print_args(e.args)

# class MyzeroDivisionError(ZeroDivisionError):
#     pass

# def do_the_division(mine):
#     if mine:
#         raise MyzeroDivisionError("some worse news")
#     else:
#         raise ZeroDivisionError("some bad news")

# try:
#     do_the_division(0)

# except ZeroDivisionError:
#     print('Division by zero')
# except Exception:
#     print('Parent Exception')

# try:
#     do_the_division(1)
# except MyzeroDivisionError:
#     print('My division by zero')
# except ZeroDivisionError:
#     print('Original division by zero')

# class PizzaError(Exception):
#     def __init__(self, pizza = 'unknown',message=''):
#         Exception.__init__(self,message)
#         self.pizza = pizza

# class TooMuchCheeseError(PizzaError):
#     def __init__(self, pizza='unknown',cheese='>100', message=''):
#         PizzaError.__init__(self,pizza,message)
#         self.cheese = cheese

# def make_pizza(pizza,cheese):
#     if pizza not in ['margherite', 'capricciose','calzone']:
#         raise PizzaError(pizza,"no such pizza on the menu")
#     if cheese > 100:
#         raise TooMuchCheeseError(pizza,cheese,"too much cheese")
#     print("pizza ready!")


# for (pz,ch) in [('calzone',0),('margherita',110),('mafia',20)]:
#     try:
#         make_pizza(pz,ch)
#     except TooMuchCheeseError as tmce:
#         print(tmce, ':',tmce.cheese)
#     except PizzaError as pe:
#         print(pe,':',pe.pizza)


# अभिषेक = "Abhishek"

# print(अभिषेक)

# أبهيشيك = "hello"
# print(أبهيشيك)

# alpha = "abdefg"
# print(alpha[1:3])
# print(alpha[3:])
# print(alpha[:3])
# print(alpha[3:-2])
# print(alpha[-3:4])
# print(alpha[::2])
# print(alpha[1::2])

# alphabet = "abcdefghijklmnopqrstuvwXyz"
# print("f" in alphabet)
# print("F" in alphabet)
# print("1" in alphabet)
# print("ghi" in alphabet)
# print("Xyz" in alphabet)
# print("-" * 20)
# print("f" not in alphabet)
# print("F" not in alphabet)
# print("1" not in alphabet)
# print("ghi" not in alphabet)
# print("Xyz" not in alphabet)

#alphabet = "abcdefghijklmnopqrstuvwXyz"
# print(alphabet)
# del alphabet[0]
# print(alphabet)
# alphabet.append("A")
# print(alphabet)
# alphabet.insert(0,"B")
# print(alphabet)

# alphabet = "A" + alphabet
# print(alphabet)
# alphabet = alphabet + "Z"
# print(alphabet)

# print(min("aAbByYzZ"))

# t = 'The knights who Say "Ni!"'
# print('[' + min(t) + ']')

# t = [0,1,2]
# print(min(t))

# print(max("aAbByYzZ"))

# t = 'The Knights who Say "Ni!"'
# print('[' + max(t) + ']')

# t = [0,1,2]
# print(max(t))

# print("aAbByYzZaA".index("b"))
# print("aAbByYzZaA".index("z"))
# print("aAbByYzZaA".index("A"))

# str_var = "abcdef"
# print(str_var)
# list_var = list(str_var)
# print(list_var)

# print("abcadef".count("a"))
# print("abcadef".count("f"))

