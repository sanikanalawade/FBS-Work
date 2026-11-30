num=int(input('Enter Number:'))
if(num>1):

    for i in range(2,num):
        print(i)
        if(num %1==0):
            print(f'{num} is not prime')
            break
    else:
        print(f'{num} is prime')
else:
   print(f'{num} is not prime')