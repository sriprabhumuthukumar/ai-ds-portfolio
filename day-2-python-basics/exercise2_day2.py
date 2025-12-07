#✅ Question 1 — Sum of all numbers
list =[2,5,4,9,6]

total=0

for num in list:
    total =total+num
print("Sum:",total)

#✅ Question 2 — Print only even numbers

list = [3, 6, 9, 12, 15, 18]

for num in list:
    if num%2==0:
     print(num)
     
#✅ Question 3 — Find the smallest number

list = [22, 5, 11, 99, 7]

print(min(list))


#✅ Question 4 — Count how many times “apple” appears

fruits = ["apple", "banana", "apple", "mango", "apple"]


print(fruits.count("apple"))

#✅ Question 5 — Reverse a string

name = "sri prabhu"

reverse_string =name[::-1]

print(reverse_string)