#Maximum Functions
from pyDatalog import pyDatalog

pyDatalog.create_terms('max1,max2,M1,M2,X,Y,Z')

# Max between two numbers
max1(X, Y, X) <= (X > Y)
max1(X, Y, Y) <= (Y > X)

# Max among three numbers
max2(X, Y, Z, X) <= (X > Y) & (X > Z)
max2(X, Y, Z, Y) <= (Y > X) & (Y > Z)
max2(X, Y, Z, Z) <= (Z > X) & (Z > Y)

# Example Queries
print(max1(5,9,M1))
print(max2(11,33,22,M2))
