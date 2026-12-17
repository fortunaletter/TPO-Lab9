from math import isqrt

class Calculator:
    def add(self,a,b):
        return a+b
    def subtract(self,a,b):
        return a-b
    def multiply(self,a,b):
        return a*b
    def divide(self,a,b):
        if b==0:
            raise ZeroDivisionError('Деление на ноль')
        return a/b
    def is_prime_number(self,n):
        return n>=2 and all(n%d!=0 for d in range(2,isqrt(n)+1))
