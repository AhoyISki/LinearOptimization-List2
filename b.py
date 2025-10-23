from pulp import *

prob = LpProblem("Prob.1.b" ,LpMinimize)
x1 = LpVariable("x1", 0) # 0 <= x1
x2 = LpVariable("x2", 0) # 0 <= x2
x3 = LpVariable("x3", 0) # 0 <= x3
x4 = LpVariable("x4", 0) # 0 <= x4
x5 = LpVariable("x5", 0) # 0 <= x4

prob += x1 + 3*x2 - 4*x3 + 0.5*x4 # funcao objetivo
prob += 3*x1 + 2*x2 - x3 >= 4 # restricao
prob += x3 + x4 >= 2 # restricao
prob += 2*x2 + x3 - x5 >= 3 # restricao

prob.solve()

print(LpStatus[prob.status])
print(value(prob.objective))
print(f'x1={value(x1)}, x2={value(x2)}, x3={value(x3)}, x4={value(x4)}')

