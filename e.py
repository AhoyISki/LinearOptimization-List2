from pulp import *

prob = LpProblem("Prob.1.e" ,LpMaximize)
x1 = LpVariable("x1", 0) # 0 <= x1
x2 = LpVariable("x2", 0) # 0 <= x2

prob += 4*x1 + 5*x2 # funcao objetivo
prob += 2*x1 + x2 <= 9 # restricao
prob += x1 <= 4 # restricao
prob += x2 <= 3 # restricao

prob.solve()

print(LpStatus[prob.status])
print(value(prob.objective))
print(f'x1={value(x1)}, x2={value(x2)}')

