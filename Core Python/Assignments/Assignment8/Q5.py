# Q5.Sum of all Prime number between 1 to n

def sum_prime(n):
    sum=0
    for num in range(2,n+1):
        if (num>1):
            for i in range(2,num):
                if(num%i==0):
                    break
            else:
                sum=sum+num
    return sum
n=int(input("Enter Number:"))
res=sum_prime(n)
print(res)
