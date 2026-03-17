from pyDatalog import pyDatalog

# problem_1: family tree
pyDatalog.create_terms('male,female,parent, brother, sister, uncle, ancestor, father, X, Y, Z')

# facts
+male('a')
+male('b')
+male('d')
+female('c')
+female('e')
+parent('a','b')
+parent('a','c')
+parent('c','d')
+parent('c','e')

# rules
# Brother: same parent, male
brother(X,Y) <= parent(Z,X) & parent(Z,Y) & male(X)
# Sister: same parent, female
sister(X,Y) <= parent(Z,X) & parent(Z,Y) & female(X)
# Father: parent and male
father(X,Y) <= parent(X,Y) & male(X)
# Uncle: parent's brother
uncle(X,Y) <= parent(Z,Y) & brother(X,Z)
# Ancestor: parent chain
ancestor(X,Y) <= parent(X,Z) & parent(Z,Y)

# queries
print('-------who is female ?-----------')
print(female(X)) 
print('-------who is a brother of c ?-----------')
print(brother(Y,'c')) 
print('-------who is a father of c ?-----------')
print(father(Z,'c')) 
print('-------who is an uncle of d ?-----------')
print(uncle(X,'d')) 
print('------- a is ancestor of whom ?-----------')
print(ancestor('a',Z))