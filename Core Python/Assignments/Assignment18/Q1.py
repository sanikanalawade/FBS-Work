# 1. Create a class Complex Number with data members as real and imag and add
# following methods :
# a. Constructor
# b. Destructor
# c. Overload +,- operator

class Complex:
    def __init__(self,real,imag):
        self.real=real
        self.imag=imag

    def getreal(self):
        return self.real
    def setreal(self,newreal):
        self.real=newreal

    def getimaag(self):
        return self.imag
    def setimag(self,newimag):
        self.imag=newimag

    def __add__(self,other):
        real=self.real+other.real
        imag=self.imag+other.imag
        print(Complex(real,imag))

    def __sub__(self, other):
        real=self.real-other.real
        imag=self.imag-other.imag
        print(Complex(real,imag))

    def __str__(self):
            return f"Real={self.real}\tImaginary={self.imag}i"

    def __del__(self):
        print('Object is Destroyed')

c1=Complex(10,20)
c2=Complex(5,10)
print(c1+c2)
print(c1-c2)

