# a=0
# while a<11:
#   print(a)
#   a+=1

#Exercise 2: Calculate sum of all numbers from 1 to a given number
# um =1
# j=int(input("enter no:"))
# sum =0
# while num<=j:
#     sum=sum+num
#     num+=1
# print(sum)

#Q:3 Exercise 3: Print multiplication table of a given number

# a=1
# num=int(input("enter no"))
# while a<=10:
# #print(a*num)
#  print(num,"x",a,"=",a*num)
# a+=1
#4 ) Exercise 4: Display numbers from a string using a loop
# num="aman"
# i=0
# while i<len(num):
#   print(num[i])
#   i+=1
#Exercise 5: Count the total number of digits in a number
num =int(input("enter a num:"))
count=0
while num>0:
    num=num//10
    count=count+1
print(count)