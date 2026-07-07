# a=lambda x,y,z,f:print(x+y+z+f)

# a(2,3,4,5)
# a=lambda x,y,z,f:print(x*y*z*f)
# a(2,3,4,5)
# b=lambda x,y:print(x-y)
# b(5,3)
# b=lambda x,y:print(x%y)
# b(4,2)
#Write a Python program to square and cube every number in a given list of integers using Lambda

# num=[1,2,3,4,5]
# squ=list(map(lambda x:x**2,num))
# cube=list(map(lambda x:x**3,num))
# print(num, "is", squ)
# print(num,"is" ,cube)

#Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
# list_2=[1,2,3,4,5]
# even_no=list(filter(lambda x:x%2==0,list_2))
# print(even_no)
# odd_no=list(filter(lambda x:x%2!=0,list_2))
# print(odd_no)




#Write a Python program to add two given lists using map and lambda.
list1 = [1,2]
list2 = [1,2]

list3=list(map(lambda x,y:x+y,list1,list2))
print(list3)

# write a program to sort  tuple using lambda
#tuples=(30,25,10,21)
# list_1=list(tuples)
# x= sorted(list_1,key=lambda y:y)
# print(x)