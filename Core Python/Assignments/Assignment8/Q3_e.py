# Q3 WAP find sum of following Series  Using Function
# 1^1+2^2^+3^3+4^4+--N^N
def sos(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+(n**i)
    return sum
n = int(input("Enter Number :"))
res=sos(n)
print(res)