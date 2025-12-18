from itertools import product

def calculate(solution,operation,operand):
    if operation=='+':
        return str(int(solution)+int(operand))
    if operation=='*':
        return str(int(solution)*int(operand))

processed_problems=[]
#print("starting")
first=True
with open("example.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        processed_line=[a for a in line.split(' ')]# if a!='']
        print(f"processed line: {processed_line}")
        #processed_problems=[()]
        if first:
            processed_problems=[[l] for l in processed_line]
            #print(f"processed problems: {processed_problems}")
        else:
            for i in range(len(processed_line)):
                processed_problems[i].append(processed_line[i])
                #print(f"processed problems: {processed_problems}")
        first=False
        #for a,  b in product(processed_problems, processed_line):
        #    print(a,b)
print(f"processed problems: {processed_problems}")

solved_values=[]
for problem in processed_problems:
    operation=problem[-1]
    solution=problem[0]
    for operand in problem[1:-1]:
        solution=calculate(solution, operation, operand)
    solved_values.append(solution)
print(f"solved values: {solved_values}")

final_solution=0
for sol in solved_values:
    final_solution+=int(sol)
print(f"the total is {final_solution}")