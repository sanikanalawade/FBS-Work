# def demo():
#     yield 10
#     yield 20
#     yield 30
# g=demo()
# print(next(g))
# print('Next value')
# print(next(g))
# print('Next value')
# print(next(g))
# print('Next value')

# using range genarator
# def demo():
#     for i in range(100,200):
#         yield i
# g=demo()
# print(next(g))
# print('Next value')
# print(next(g))
# print('Next value')
# print(next(g))
# print('Next value')

# list=[i for i in range(100,201)]
# print(list)
list=(i for i in range(100,201))
print(list)
print(next(list))
print(next(list))
print(next(list))
print(next(list))
# print(type(next(list)))
print(type(list))
