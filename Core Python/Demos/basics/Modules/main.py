# 1 direct import-import module name
# import cal
# num1=int(input("Enter Number1"))
# num2=int(input("Enter Number2"))
# cal.add(num1,num2)
# cal.sub(num1,num2)
# cal.mul(num1,num2)
# cal.div(num1,num2)
# print(cal.x)

# 2 from modulenname import member
# from cal import add
# num1=int(input("Enter Number 1:")) 
# num2=int(input("Enter Number 2:"))
# add(num1,num2)

# 3 from modulenname import multiple  member
# from cal import add,sub,x
# num1=int(input("Enter Number 1:")) 
# num2=int(input("Enter Number 2:"))
# add(num1,num2)
# sub(num1,num2)
# print(x)

# 4 from modulenname import all thing
# from cal import add
# num1=int(input("Enter Number 1:")) 
# num2=int(input("Enter Number 2:"))
# add(num1,num2)

#5 By using alice name
import cal as s
s.add(10,2)
print(s.x)

        
    
        


