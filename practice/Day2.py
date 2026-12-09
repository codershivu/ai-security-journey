# 1. Create a function that returns the sum of all numbers in a list without using sum().

# list = [50,60,80,90]
# temp =0
# for i in list:
#     temp = i+temp
# print("Total value is",temp)

# 2. Find the largest and smallest values in a list using loops without max() or min().
# numbers = [12, 5, 90, 2, 100,1]
# current_value = 0
# updated_value = 0

# for num in numbers:
#     current_value = num
#     if current_value > updated_value:
#         updated_value = current_value
#         pass
#     else:
#         continue
# print(updated_value)

# for num in numbers:
#     current_value=num
#     if current_value<updated_value:
#         updated_value=current_value
#         pass
#     else:
#         continue
# print(updated_value)

# 3. Use a set to remove duplicate values from a list.

# numbers = [1, 2, 2, 3, 3, 4]
# uniq_number =[]
# for num in numbers:
#     if num not in uniq_number:
#         uniq_number.append(num)

# print(uniq_number)

# 6. Rewrite yesterday's calculator using separate functions for each operation. Handle zero and negative denominators correctly.

# def add(a,b):
#     print("Result:",a+b)

# def sub(a,b):
#     print("Result:",a-b)

# def div(a,b):
#     if b >0 :
#         print("Result:",a/b)
#     else:
#         print("Error: Divide by zero is not posible ")
    
# def mul(a,b):
#     print("Result:",a*b)

# def mod(a,b):
#     if b >0:
#         print("Result:",a%b) 
#     else:
#         print("Error: Moduls should not be 0")

# print("1.Addition")
# print("2.Subtraction")
# print("3.Division")
# print("4.Multiplication")
# print("5.Modulus")
# ch = input("Choose which operation to perform:")
# if ch != "":
#     a,b = map(int,input("Enter two values:").split(","))
#     if ch == "1" or ch =="Addition":
#         add(a,b)

#     elif ch == "2" or ch =="Subtraction":
#         sub(a,b)

#     elif ch == "3" or ch =="Division":
#         div(a,b)

#     elif ch == "4" or ch =="Multiplication":
#         mul(a,b)

#     elif ch == "5" or ch =="Modulus":
#         mod(a,b)

# else:
#     print("Choose appropriate choice")

# 7. Write a function that accepts a sample password and returns its checklist score.

# from getpass import getpass

# def passsword_cheak(passsword):
#     score =0
#     if len(passsword) >=12:
#         score +=1

#     if any(char.islower() for char in passsword):
#         score +=1

#     if any(char.isdigit() for char in passsword):
#         score +=1

#     if any(char.isupper() for char in passsword):
#         score +=1

#     if any(not char.isalnum() and not char.isspace()
#         for char in passsword):
#         score += 1

#     print("Score is:",score)

# passsword = getpass("Enter your password:")
# passsword_cheak(passsword)

# 8. Use a set to count unique fictional IP addresses in a list.

# ip_address= ['192.0.2.1', '192.0.2.2', '192.0.2.1']
# uniq_ipadress = len(set(ip_address))
# print(f"{uniq_ipadress} uniq Ip adress")