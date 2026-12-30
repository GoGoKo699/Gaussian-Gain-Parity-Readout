from fractions import Fraction as F
from math import comb, factorial
def integral(i,j,r):
    return sum(F((-1)**(k+l)*comb(i,k)*comb(j,l)*factorial(k+l),
                 factorial(k)*factorial(l))/r**(k+l+1)
               for k in range(i+1) for l in range(j+1))
def scores(r):
    return [sum((-1)**j*integral(i,j,r) for j in range(4)) for i in range(5)]
assert scores(F(1)) == [1,-1,1,-1,0]
assert scores(F(6,5))[0] != 1
print(*scores(F(1)))
