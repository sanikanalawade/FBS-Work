# Q3 WAP find sum of following Series  Using Function
# 1!+2!+3!+4!---+N

def sof(n):
    fact=1
    sum=0
    for i in range(1,n+1):
        fact=fact*i
        
    return fact
n = int(input("Enter Number :"))
res=sof(n)
print(res)