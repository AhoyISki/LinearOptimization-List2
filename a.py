from pulp import *

prob = LpProblem("Prob.1.a" ,LpMaximize)
x1 = LpVariable("x1", 0) # 0 <= x1
x2 = LpVariable("x2", 0) # 0 <= x2
x3 = LpVariable("x3", 0) # 0 <= x3
x4 = LpVariable("x4", 0) # 0 <= x4

prob += x1 + x2 - 2*x3 + 2*x4 # funcao objetivo
prob += x1 - x2 - x3 - 2*x4 >= 2 # restricao
prob += x1 + x2 + x4 <= 8 # restricao
prob += x1 + 2*x2 - x3 == 4 # restricao

prob.solve()

print(LpStatus[prob.status])
print(value(prob.objective))
print(f'x1={value(x1)}, x2={value(x2)}, x3={value(x3)}, x4={value(x4)}')
