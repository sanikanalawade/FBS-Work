# import math
# print(math.sqrt(36))
# print(math.pow(2,2))
# print(math.ceil(4.1))
# print(math.floor(8.9))
# print(math.factorial(6))
# print(math.isqrt(8))
# print(math.log(3))

# import random
# # print(random.randint(1,34))
# # print(int(random.random()*10000))
# # print(random.randrange(2,20,2))
# li=["Virat","Sachin","MSD","Rohit"]
# print(random.choice(li))
# print("Unshuffal list=",li)
# # li(12,56,32)
# random.shuffle(li)
# print("Shuffle list",li)

# import time
# print(time.time())
# print("FBS")
# time.sleep(5)
# print(time.localtime())

import datetime as d
print(d.date.today())
print(d.datetime.now())  
now=d.datetime.now()
print(now.hour,":",now.minute,":",now.second) 
print(f"Hr={now.hour}")
print(f'Min="{now.minute}')
print(f'Sec={now.second}')