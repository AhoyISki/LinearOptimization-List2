from pulp import *

prob = LpProblem("Prob.1.c" ,LpMaximize)
x1 = LpVariable("x1", 0) # 0 <= x1
x2 = LpVariable("x2", 0) # 0 <= x2

prob += x1 + 2*x2 # funcao objetivo
prob += 2*x1 + x2 <= 10 # restricao
prob += 2*x1 + x2 <= 16 # restricao
prob += -x1 + x2 <= 3 # restricao

prob.solve()

print(LpStatus[prob.status])
print(value(prob.objective))
print(f'x1={value(x1)}, x2={value(x2)}')
