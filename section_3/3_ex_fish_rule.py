from pyDatalog import pyDatalog

# example of rules
# rule : if X can swim AND live in water then X is a fish
# step_1 : create_terms("variables") : to create variables
pyDatalog.create_terms('X, can, live, fish')

# step_2 : define the rule
fish(X) <= can(X,'swim') & live(X,'water')

# step_3 : add facts
+can('salmon','swim')
+live('salmon','water')

# step_4 : query the rule
print('-------who is a fish ?-----------')
print(fish(X))