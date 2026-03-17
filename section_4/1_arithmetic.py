#Arithmetic operations
from pyDatalog import pyDatalog

pyDatalog.create_terms('X,Y,Z,S,add,mul,div,sub')

# Addition: Z = X + Y
add(X, Y, Z) <= (Z == X + Y)

# Division: Z = X / Y
div(X, Y, Z) <= (Z == X / Y)

# Multiplication: Z = X * Y
mul(X, Y, Z) <= (Z == X * Y)

# Subtraction: Z = X - Y
sub(X, Y, Z) <= (Z == X - Y)

# Example Queries
print(add(5, 9.5, X))
print(div(9, 3, Y))
print(mul(3, 5, Z))
print(sub(7, 5, S))
print('____________________________')