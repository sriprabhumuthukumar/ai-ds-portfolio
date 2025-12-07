#Challenge 1 — Sum of odd numbers

List= [3,7,2,9,12,15]
total=0


for num in List:
    if num %2 !=0:
        total =total+num
print(total)


#Challenge 2 — Print numbers greater than 10

List = [4, 11, 9, 21, 7, 15]

for num in List:
    if num>10:
     print(num)


#Challenge 3 — Count vowels in a string

me ="SrI Prabhu"
she =["j","a","n","a","n","i"]
count =0

for char in me.lower():
   if char in she:
      count +=1
print("matches",count)


#Challenge 4 — Multiply all numbers by 3

List = [2, 5, 8, 1]

for num in List:
   print(num*3)

#Challenge 5 — Find the second largest number

List = [12, 45, 7, 34, 89, 23]

s= List.sort()

sl =List[-1]

print(sl)
