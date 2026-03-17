#Factorial num!
from pyDatalog import pyDatalog

pyDatalog.create_terms('fact,N,F,F1,R')
#the base case AFTER the recursive case in pyDatalog.
# Base case
+fact(1,1)

# Recursive case
fact(N, F) <= (N > 1) & fact(N-1, F1) & (F == N * F1)

#Queries
print(fact(5,R))
print(fact(3,R))

'''
N*(N-1)!
fact(5) = 5 × fact(4)
fact(4) = 4 × fact(3)
fact(3) = 3 × fact(2)
fact(2) = 2 × fact(1)
fact(1)=1
...
'''