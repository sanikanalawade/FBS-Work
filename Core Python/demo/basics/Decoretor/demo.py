# We can store function in variable
# def demo():
#     print('I am from demo')
# a=10
# b=demo
# print("Type of demo=",type(demo))
# print("Type of b=",type(b))
# print("Function demo",demo())
# demo()
# b()

#pass the function as an argument to another function
# def fun1():
#     print("I am from Function 1")
# # fun1()
# def fun2(a):
#     print("I am from Function 2")
#     a()
# fun2(fun1)

#return inner function from  outer function
# def outer():
#     print("Outer is Called")
#     def innerFunction():
#         print("Inner Function is called")
#     return innerFunction
# a=outer()
# a()

# Closur-
# def outer():
#     print("Outer is Called")
#     var="Sanika"
#     def innerFunction():
#         print("Inner Function is called",var)
#     return innerFunction
# a=outer()
# a()


#Decoretor
def demo(fun):
    print("Outer is Called")
    def wrapper():
        print("Before calling your function all task will be performed here")
        fun()
        print("After calling your function all task will be performed here")
    return wrapper
@demo
def login():
    print("\n Login is Done\n")

@demo
def logout():
    print("\n Logout is Done\n")

a=demo(login)
a()
b=demo(logout)
b()
login()
logout()