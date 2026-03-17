# basic_facts.py
# install pydatalog
# pip install pydatalog
# importing the library
from pyDatalog import pyDatalog

# facts
# +predicate(constant).
pyDatalog.create_terms('male, father, mark, X, Y')
+male('john')
+male('fady')
+father('john', 'michael')
+mark('john',80) 

print('------who is male ?------------')
print(male(X))
print('-------who is a father to whom ?-----------')
print(father(X,Y))
print('-------who is a father of michael ?-----------')
print(father(X,'michael'))
print('-------what is john\'s mark ?-----------')
print(mark(X,80))