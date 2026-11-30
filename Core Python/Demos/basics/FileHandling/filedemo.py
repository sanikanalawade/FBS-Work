# f=open("abc.txt",'r')
# # d=f.read()
# # d=f.readlines()
# d=f.readline()
# print(d)

# Write
# f=open("abc.txt",'w')
# # f.write("RCB Won the 2 Cups")
# # f.write("\n__BAN for 4 years")
# li=["RCB Won the 2 cups","\n Csk won the 5 Cups","\n MI Won the 5 Cups"]
# f.writelines(li)

# append
# f=open("abcd.txt",'a')
# f.write("\n GT Won 1 Cup")


# f=open("abc.txt",'a')
# f.write("\n GT Won 1 Cup")

with open("abc.txt",'w')as f:
    f.write("\n RR won the 1 cup")
    # f.close()
