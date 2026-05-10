
# i=1
# while i<=50000:
#     print("Zishan",i)
#     i=i+1

# i=1
# while i<=10:
#     print(i)    
#     i=i+1
# print("loop ended")


# i=10
# while i>=1:
#     print(i)    
#     i=i-1
# print("loop ended")
# .........................................................................
#Print numbers from 1 to 100

# i=1
# while i<=100:
#     print(i)    
#     i=i+1   

# print("loop ended")
# .............................................................................
#Print numbers from 100 to 1

# i=100
# while i>=1:
#     print(i)    
#     i=i-1   

# print("loop ended")
# ...........................................................................

#Print the Multiplication table of a number n

# i=1
# n=int(input("Enter the number:"))
# while i<=10:
#     print("n * ", i, "=", i*n)
#     i=i+1
# ......................................................................................./
# #Print the elements using loop

# num=[1,4,9,16,25,36,49,64,81,100]

# idx=0
# while idx<len(num):
#     print(num[idx]) #index number, like array(list)
#     idx=idx+1

# .........................................................
# Finding number x from the tuple using loop

# num=[1,4,9,16,25,36,49,64,81,9,100,36]
# x=int(input("Enter the number to be searched:"))

# idx=0 #initialization

# while idx<len(num):
#     if (num[idx]==x):
#         print ("number found at index", idx)
#         break
#     else:
#         print("Finding....")
#     idx=idx+1

# ...............................................................

# i=1
# while i<=5:
#     print (i)

#     if(i==3): 
#         break
#     i=i+1
# print("End of loop")
# .....................

# i=0
# while i<=5:
#     i=i+1
#     if(i==3): 
#         continue #Works as skip
#     print (i)   

# ................................................................
# i=1
# while i<=20:
#     if(i % 2 != 0): 
#         i=i+1
#         continue #Works as skip
#     print (i)   
#     i=i+1
# ....................................................

# tup=(1,2,3,4,5,6,7,8)

# for element in tup :
#     print(element)
# .........................................

# str="Zishan Ahmmed"

# for char in str : 
#     if(char== 't'):
#         print("char  t found")#str ar bairer kichu test korte dele(achr amon character  condition a dele simply print korbe)
#         break
#     print(char)
# else :
#   print("End Process")
# ............................................    
# list = [1,4,9,16,25,36,49,64,81,100]

# for ele in list:
#     print(ele)
# ........................................

# tup=(1,4,9,16,25,36,49,64,81,100)
 
# idx=0 
# x=int(input("Enter the number :")) 
# for ele in tup :

#     if(ele==x):
#         print("Element found at",idx)
#         break
#     idx=idx+1
# else:
#     print("Search End")    
# ........................................................................

# for i in range(10) : #range(stop)
#     print(i)

# for i in range(2,10) : #range(start,stop)
#     print(i)

# for i in range(2,101,2) : #range(start,stop,step)
#     print(i)

# ...............................................

# print numbers from 1 to 100

# for i in range (1,101):
#     print (i)
# .................................................................
    # print numbers from 1 to 100

# for i in range (100,0,-1):
#     print (i)
# ..............................................
# Multiplication table of any number 

# n= int(input("Enter the number: "))
# ................................
# i=1
# while (i<=10):
#     print (n * i)

#     i=i+1
# ....................................

# for i in range (1,11):
#     print (i* n)
# .............................................................

#WAP to find the sum of first n numbers (using while loop)


# n=int(input("Enter the number: "))
# sum =0
# i=1
# while(i<=n):
#     sum = sum+i
#     i=i+1
# print("Sum :",sum)  
# .................................................................
# Factorial 

# using while Loop...

# n=int(input("Enter the number: "))
# fact =1
# i=1
# while(i<=n):
#      fact = fact*i
#      i=i+1
# print("Factorial :",fact)


# using for Loop...

# n=int(input("Enter the number: "))

# fact=1
# for i in range (1,n+1):
#     fact = fact*i
# print("Factorial :",fact)   