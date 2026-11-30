gender=input("Enter gender f/B :")
Age =int(input('Enter Age :'))
if(gender =='f'):
    if(Age>=18):
        print('Girls is eligible for Marrige')
    else:
        print('Girls Not eligible')
else:
    if(Age>=18):
        print('Boys is eligible for Marrige')
    else:
        print('Boys Not eligible')