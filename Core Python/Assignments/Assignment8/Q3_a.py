# Q3 WAP find sum of following Series  Using Function
# 1+2+3+4+---+N
def sos(n):
    i=1
    sum=0
    while(i<=n):
        sum=sum+i
        i+=1
    return sum
n = int(input("Enter Number :"))
res=sos(n)
print(res)