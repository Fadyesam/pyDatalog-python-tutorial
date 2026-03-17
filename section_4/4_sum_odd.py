#Sum of Odd Numbers
from pyDatalog import pyDatalog

pyDatalog.create_terms('sumo,N,S,S1,O')

# Base case
+sumo(1,1)

# Recursive case
sumo(N, S) <= (N > 1) & sumo(N-2, S1) & (S == N + S1)


print(sumo(7,O))

#7 + 5 + 3 + 1 = 16
'''
sumo(7) = 7 + sumo(5)
sumo(5) = 5 + sumo(3)
sumo(3) = 3 + sumo(1)
sumo(1) = 1   ← base case
'''