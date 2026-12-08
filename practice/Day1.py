# 1. Accept a name, age and degree from the user and display a formatted introduction.

name= input("Enter your name:")
age=int(input("Enter your age:"))
degree=input("Enter Your degree:")

print(name,"is",age,"years old and studying",degree)

# 2. Accept an integer and determine whether it is even or odd.

num=int(input("Enter a number:"))
if num %2==0:
    print("Even")

else:
    print("Odd")

# 3. Accept three numbers and find the largest using conditional statements.
num1, num2, num3 = map(int, input("Enter three numbers: ").split(","))
if num1 >num2 and num1 > num3:
    print("Greater number is:",num1)

elif num2>num1 and num2>num3:
    print("Greater number is:",num2)

elif num3>num1 and num3>num2:
    print("Greater number is:",num3)

# 4. Create a calculator supporting addition, subtraction, multiplication and division. Handle division by zero.

num1 = float(input("Enter a number:"))
operator = input("Enter a oparator(+,/,%,-,*):")
num2 = float(input("Enter second number:"))

if operator == "+" :
    print("Result:",num1+num2)

elif operator == "-" :
    print("Result:",num1-num2)

elif operator == "/":
    if num2 >0:
        print("Result:",num1/num2)
    else:
        print("Enter positive dinominator")

elif operator == "%":
    print("Result:",num1%num2)

elif operator == "*":
    print("Result:",num1*num2)

else:
    print("invalid operator")


# 5. Count uppercase letters, lowercase letters, digits and special characters in a string.

text = input("Enter a string:")

uppercase =0
lowercase = 0
digits =0
special_characters =("!@#$%^&*")
special=0

for i in text:
    if i.isupper():
        uppercase += 1
    
for i in text:
    if i.islower():
        lowercase +=1

for i in text:
    if i.isdigit():
        digits += 1

for i in text:
    if i in special_characters: 
        special += 1

print("Uppercase :",uppercase)
print("lowercase :",lowercase)
print("digits :",digits)
print("Special charecters",special)

6. Reverse a string using a loop or string slicing.

text = input("Enter a string:")
rev = ""
for char in text:
    rev = char+rev

print(rev)

   
# 7. Check whether a word reads the same forwards and backwards.

text = input("Enter a string:")
rev = ""

for char in text:
    rev= char +rev

if rev == text:
    print ("Palindrome")

else:
    print("Not Palindrome")

8. Check whether a sample password contains at least 12 characters.
text = input("Enter password:")
if len(text) >= 12:
    print("Good passsword")
else:
    print("Too short")

# 9. Create a local demonstration login program that allows only three incorrect attempts. Use fictional credentials.

current_passwd = "Admin@123"
for i in range(3):
    password = input("Enter your password:")
    if password == current_passwd:
        print("Password is correct")
        break;
    else:
        print("Incorrect password !")
        continue


# 10. Count successful and failed login events in a predefined Python list.

temp_lis=[]
suc = "successful"
fail = "failed"
current_passwd = "Admin@123"
for i in range(4):
    password = input("Enter your password:")
    if password == current_passwd:
        temp_lis.append(suc)
    else:
        temp_lis.append(fail)

print(temp_lis)


# Day1 mini project
from getpass import getpass

passsword = getpass("Enter a password:")
score =0
uppercase =0
lowercase = 0
digits =0
special_characters =("!@#$%^&*")
special=0

if len(passsword) >= 12:
    score+=1;

for i in passsword:
    if i.isupper():
        score+=1;
        break
    
for i in passsword:
    if i.islower():
        score+=1;
        break

for i in passsword:
    if i.isdigit():
        score+=1;
        break

for i in passsword:
    if i in special_characters: 
       score+=1;
       break

print("Password score:", score, "/ 5")