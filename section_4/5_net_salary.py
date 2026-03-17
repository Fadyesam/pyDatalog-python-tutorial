#Net Salary Calculator
#إيجاد الراتب الصافي  بعد خصم 22% ضريبة لكل موظف
#الراتب الصافي = الراتب الإجمالي × (1 - معدل الضريبة)
from pyDatalog import pyDatalog

pyDatalog.create_terms('X,Y,Z,N,salary,net_salary')

# Facts: Employee salaries
+salary('Ahmed', 460)
+salary('Ali', 650)
+salary('sara', 560)
+salary('mariam', 670)
+salary('john', 960)
+salary('mina', 810)

# Rule: Net salary with 22% tax
net_salary(X, Y) <= salary(X, Z) & (Y == Z * (1 - 0.22))

#Queries
print(net_salary('Ahmed',Y))
print(net_salary(X,Y))
print('_______________')
    
# Another method to show result
result = net_salary('Ahmed',Y).data[0][0]   
print('Net salary of Ahmed is:', result)
print('______________')
    
for answer in net_salary(X,Y).data:
    print(answer)