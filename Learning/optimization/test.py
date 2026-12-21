import pulp
import random


#Create problem
problem = pulp.LpProblem("testProblem", pulp.LpMaximize)

#Define parameters
n = 10
maxW = 20
random.seed(7)
w = [random.randint(1, 10) for _ in range(n)]
u = [random.randint(0, 10) for _ in range(n)]

#Define variables
x = problem.add_variable_dict("x", range(10), cat="Binary")

#Objective function
problem += pulp.lpSum([u[i]*x[i] for i in range(n)])

#Constraints
problem += pulp.lpSum([w[i]*x[i] for i in range(n)]) <= maxW, "maxWeight"


result = problem.solve(pulp.HiGHS(msg=True))
status = result.status_str
objective = result.objective
time = result.time


if(status=="Optimal"):
    print("Factible")
    print(f"objective = {objective}")
    for i, x in x.items():
        print(f"{x} = {x.varValue}")
elif(status=="Infeasible"):
    print("¡Infactible!")
else:
    print("Sin restricción limitante")

