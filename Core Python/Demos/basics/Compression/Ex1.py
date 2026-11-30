#Wap add li1 element in li2
li1=[10,20,30,40]
li2=[ x for x in li1]
# print(li2)

# Wap mulitiply by 10
li1=[10,20,30,40]
li2=[ x*10 for x in li1]
# print(li2)

#Wap square of element
li1=[10,20,30,40]
li2=[ x**2 for x in li1]
# print(li2)


li1=[2,3,4,5,6]
li2=[x**3 for x in li1]
# print("Old list",li1)
# print("New list",li2)


# Start=int(input("Enter Start Number:"))
# End=int(input("Enter end Number"))
# li=[]
# for i in range(Start,End+1):
#     li.append(i**0.5)
# print(li)

#With Compherssion
# Start=int(input("Enter Start Number:"))
# End=int(input("Enter end Number"))
# li=[]
# li=[i**0.5 for i in range(Start,End+1)]
# print(li)
    

# Start=int(input("Enter Start Number:"))
# End=int(input("Enter end Number"))
# li=[]
# for i in range(Start,End+1):
#     if(i%2!=0):
#         li.append(i*i)
# print(li)

#With Compherssion Filtering
# Start=int(input("Enter Start Number:"))
# End=int(input("Enter end Number"))
# li=[i*i for i in range(Start,End+1) if i%2!=0]
# print(li)

li1=[3,9,18,45,30]
li2=[]
for i in li1:
    if(i%2==0):
        li2.append('Even')
    else:
        li2.append('odd')
print(li2)

li=[4,9,11,15]
li2={}
for i in li:
    li2[i]=i*i
print(li2)

li=[4,9,11,15]
li2={i*i for i in li}
print(li2)



