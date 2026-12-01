# 3. Accept no. of passengers from user and per ticket cost. Then accept age of each
# passenger and then calculate total amount to ticket to travel for all of them based on
# following condition :
# a. Children below 12 = 30% discount
# b. Senior citizen (above 59) = 50% discount
# c. Others need to pay full.
n=int(input('Enter Number Passanger:'))
i=1
Total=0
while(i<=n):
    Age=int(input(f"Enter Age:{i}Person"))
    Tk=float(input(f"Enter float:{i}Person"))
    if(Age<12):
        Total=Total+(Tk-Tk*0.3)
    elif(Age>59):
        Total=Total+(Tk-Tk*0.5)
    else:
        Total=Total+Tk
    i=i+1
print(f"Total amount Ticket{Total}")