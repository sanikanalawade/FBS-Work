num=int(input('Enter Number:'))
for i in range(2,num):
    print(i)
    if(num %i==0):
        print(f'{num} is not prime')
        break
else:
    print(f'{num} is prime')