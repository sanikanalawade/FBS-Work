# 1. Write a program to prompt user to enter userid and password. If Id and
# password is incorrect give him chance to re-enter the credentials. Let him try 3
# times. After that program to terminate.
user_id='admin'
password='123'
atempt=1
while(atempt<=3):
    uid=input('Enter user_id:')
    pd=input('Enter password :')
    if(user_id==uid and password==pd):
        print('Login Succefully')
        break
    else:
        print('Invalid Login')
        atempt=atempt+1
if(atempt==4):
    print('Program terminate')