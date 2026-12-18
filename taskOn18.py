#1. Create a list of numbers and use slicing to reverse the list. Then print each element using a for loop.
ab = [11,12,13,14,15,16,17,18,19,20]
cd = ab[::-1]
print (cd)
for i in cd:
    print (i)

#2. Create a list of 10 numbers and print every second element using a for loop and slicing.
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
for i in numbers[::1]:
    print(i)

#3. Create a list of 5 names. Use slicing to select the first 3 names and print them using a for loop.
names = ["manju" , "rohan" , "hima" , "krishna" , "anoop"]
for i in names[0:3]:
    print (i)

#4. Create a list of numbers from 1 to 10. Find the sum of the first 5 elements using slicing and a for loop.
ef = [1,2,3,4,5,6,7,8,9,10]
tot = 0
for i in ef[0:5]:
    tot = tot + i
print(tot)

#5. Create a list of 10 numbers. Print the elements from index 2 to index 7 using slicing and a for loop.
gh = [1,2,3,4,5,6,7,8,9,10]
for i in gh[2:8]:
    print (i)

#6. Create a list of numbers and print the last 4 elements in reverse order using slicing and a for loop.

ij= [10,22,32,45,14,67,88,93,13]
for i in ij[9:4:-1]:
    print (i)

#7. Create a list of 10 numbers. Extract the even-indexed elements using slicing and print them using a for loop.
kl = [2,34,56,72,1,4,57,99,23,24]
for i in kl[0::2]:
    print (i)

#8. Create a list of 10 numbers. Find the sum of alternate elements using slicing and a for loop.
mn = [2,34,56,72,1,4,57,99,23,24]
tot =0
for i in mn[0::2]:
    tot =tot + i
print(tot)


