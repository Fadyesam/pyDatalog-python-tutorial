# gender_facts_rules.py
from pyDatalog import pyDatalog

# rules
# +predicate(variable) <= predicate(variable)
# syntax for rules : conclusion <= condition1 & condition2 & ...

# example:
# step_1 : create_terms("variables") : to create variables
pyDatalog.create_terms('X, male, female')

# step_2 : add facts
+male('aly')
+male('saied')
+female('sara')
+female('mona')

# step_3 : querying the facts
print('------who is male ?------------')
print(male(X))
print('-------who is female ?-----------')
print(female(X))