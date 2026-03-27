# mylist=["prashant","komal","ankush","ashish",77,"sandip",60.52,"prashant"]
# print(mylist)

# print(type(mylist))
# print(mylist[0])
# print(mylist[1])
# print(mylist[2])
# print(mylist[-1])
# print(mylist[2:5])
# print(mylist[:5])
# print(mylist[1:])
# print(mylist[1:8:2])
# print(mylist[:])
# print(mylist[::-1])

# mylist[2]="akshay"
# print(mylist)
# # how to change the index value
# print(mylist[0])
# print(mylist[1])
# print(mylist[2])
# print(mylist[-1])
# print(mylist[2:5])
# print(mylist[:5])
# print(mylist[1:])
# print(mylist[1:8:2])
# print(mylist[:])
# print(mylist[::-1])

# #
# if"ankush" in mylist:
#   print("yes ankush is available")
# else:
#   print('not available')

# #
# mylist.append('harsh')
# mylist.append("laxman")
# print(mylist)

# #
# mylist.insert(1,"sanket")
# print(mylist)

# #
# mylist.remove("sandip")
# print(mylist)

# #
# newlist=mylist.copy() #cloning
# print(mylist)
# print(newlist)


# mlist=[['prashant','jha'],['85.56'],[440022,"yyy"]]
# print(mlist)
# #print(mlist[row][col])
# print(mlist[0][0])
# print(mlist[0][1])
# print(mlist[1][0])
# print(mlist[2][0])
# print(mlist[2][1])

# list1=["prashant","jha"]
# print(list1*2)

# list2=[50,25.50]
# print(list1+list2)

# list2=[50,25.50,'prashant']
# del list2[2]
# print(list2)

# v=[1,2,3,4,5]
# for i in v:
# 	print(i)

# list3=[50,25.50,'prashant']
# list3.clear()
# print(list3) #()

# name="prashant"
# print(name)
# myname=list(name)
# print(myname)

# mylist=[40,30,20,10]
# mylist.reverse
# print(mylist)

#sorting
# mylist=[44,22,77,0,9,88]
# mylist.sort()
# print(mylist)

# mylist=[44,22,77,0,9,88]
# newlist=mylist
# print(id(mylist))
# print(id(newlist))

# mytuple=("prashnat","ashish","rahul","sandip","komal","ankush","rajesh",23,3.15,77,"sandip")
# print(mytuple)
# print(type(mytuple))

# mytuple[2]="sunil"
# print(mytuple)

# print('z' in "prashant")
# print('z' not in "prashant")
# print('a' in "prashant")

# mylist=[3,5,2,8,9]
# print(3 in mylist)

# a=10
# b=15
# print(id(a))
# print(id(b))
# print(a is b)
# print(a is not b)

# myset={1,2,"sanjay",5.66,"rahul","ayush","ramesh","ankith","rishikesh"}
# print(myset)
# #print(type(myset))
# myset.discard(3)
# print(myset)

# myset={10,20,30,40}
# yorset={"prashant","jha"}
# newset=myset.union(yorset)
# print(newset)

#intersection return common element
# myset={10,20,30,40}
# yorset={10,50,60,30}
# print(myset.intersection(yorset))

#difference()methodn this will return the element
# myset={10,20,30,40}
# yorset={10,50,60,30}
# print(myset.difference(yorset))

#clear() we can use to clear data
#pop() method is used to remove object

# myset={10,20,30,40}
# print(myset.pop())

#Nested if else:
# a=int(input("enter the value of a:"))
# b=int(input("enter the value of b:"))
# c=int(input("enter the value of c:"))

# if a>b:
# 	if a>c:
# 		print("A is greater")
# 	else:
# 		print("C is greater")

# else:
# 	if b>c: 
# 		print("B is greater")
# 	else:
# 		print("C is greater")
# 50

# mylist=[3,5,6,8,2]
# for i in mylist:
#     print(i)

#for(initialization; condition; inc/dec)
# for i in range(1,11): #i=1
#     print(i*2," ",i*3," ",i*4)


# username=input("enter username:")
# password=input("enter password:")
# if username==password:
#     print("login successful")
# else:
#     print("invalid login")

# brand= input("enter your coldrink name either in upper case or in lower case but not combine:")

# if brand =="pepsi" or brand == "PEPSI":
#     print("swag")
# elif brand == "dew" or brand == "DEW"
#     print("dar age jeet hai")
# elif brand == "thumup" or brand == "THUMSUP"
#     prind("taste the thunder")
# else:
#     print('go with your brand')


# n1=int(input("enter first number:"))
# n2=int(input("enter second number:"))
# n3=int(input("enter third number:"))

# if n1>n2 and n1>n3:
#     print("Biggest number is:",n1)
# elif n2>n3:
#     print("Biggest number is:",n2)
# else :
#     print("Biggest number is:",n3)


count =0
for i in range(9):
    if i%2 == 0:
else:
    print(i)
    count +=1
    print("count =", count)

















