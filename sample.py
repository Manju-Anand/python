# if elif else
# tot=int(input("Enter Your Total Mark :"))
# if (tot>90):
#     print("You have A+ grade")
# elif (tot >=75 and tot <=90):
#     print("You have A grade")
# elif (tot >=60 and tot <=74):
#     print("You have B grade")
# elif (tot >=45 and tot <=59):
#     print("You have C grade")
# elif (tot >=20 and tot <=44):
#     print("You have D grade")
# elif (tot <20):
#     print("You have E grade")
# else:
#     print("Invalid Input")

# nested if
# num=9
# if num>0:
#     if num%2==0:
#         print("")
#         else:
#             print("")
# else:
#     print("")

# task
# age=int(input("Enter age"))
# sal=int(input("Enter Salary"))
# if (age>=21 and sal>=25000):
#     # if(sal>=25000):
#         print("Loan Approved")
#     # else:
#     #     print("Salary should be above 25000")
# else:
#     print("Age should be equal to or greater than 21")

# shopping discount: get the tot shopping amt:
# ->above 5000:20% discount
# ->above 3000: 10% discount
# ->otherwise : no discount

# totamt=int(input("Enter Total Amount"))
# if totamt>5000:
#     disamt=totamt * 20/100
#     gtotal=totamt - disamt
#     print("Discount : ",disamt)
#     print("Amount to Pay :", gtotal)
# elif totamt>3000:
#     disamt=totamt * 10/100
#     gtotal=totamt - disamt
#     print("Discount : ",disamt)
#     print("Amount to Pay :", gtotal)
# else:
#     print("No discount")
#     print("Amount to pay :", totamt)

# Shopping Discount === task on 16/12 ==first task
# samount=int(input("Enter shopping Amount : "))
# if samount>3000:
#     mcard=input("Domyou have a membership card? Yes or No  ")
#     if mcard=="Yes":
#         disamt=samount * 20/100
#         gtotal=samount - disamt
#         print("Discount : ",disamt)
#         print("Amount to Pay :", gtotal)
#     else :
#         disamt=samount * 10/100
#         gtotal=samount - disamt
#         print("Discount : ",disamt)
#         print("Amount to Pay :", gtotal)

# else:
#     print("No discount")
#     print("Amount to pay :", samount)

# driving license eligibility  2nd task
# age=int(input("Enter Your Age : "))
# if age>=18:
#     chk=input("Have you completed the Driving test? Yes or No  ")
#     if chk=="Yes":
#         print("License Approved")
#     else:
#         print("Driving Test Pending")
# else:
#     print("Not Eligible")

# for i in range(1,10,2):
#     print(i)
# for i in range(2,20,2):
#     print(i)


# num=int(input("Add a Number : "))
# for i in range(1,10):
#     print (num, "x" , i , "=" , num * i)

# fruits = ["apple", "banana", "cherry"]
# print(fruits[0])
# print(fruits[-1])

# numbers = [9,35,6,3,8,4,7,2,75,34,768]

# for i in range(0, len(numbers)):
#     odd = numbers[i] % 2
#     if (odd != 0):
#         print(numbers[i])

# no1 = [4,5,6,7,8]
# tot = 0
# for i in range(0, len(no1)):
#     tot = tot + no1[i]
# print(tot)

# nums = [10,20,30,40,50]
# print(nums[1:4])
# print(nums[1:4:2])
# print(nums[:3])
# print(nums[2:])
# print(nums[::3])
# print(nums[::1])
# print(nums[::-1])

task = [11,12,13,14,15,16,17,18,19,20]
print(task[0:5])
print(task[2:6])
print(task[2::-1])
print(task[0:7])
    

    






