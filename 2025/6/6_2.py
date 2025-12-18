from itertools import product

def calculate(solution,operation,operand):
    if operation=='+':
        return str(int(solution)+int(operand))
    if operation=='*':
        return str(int(solution)*int(operand))

processed_problems=[]
#print("starting")
first=True
with open("input.txt") as file:
    raw_lines=[]
    for line in file:
        #line = line.strip()
        raw_lines.append(line)
        if not line:
            continue
    print(f"Raw lines: {raw_lines}")
    processed_cols=[]
    for i in range(len(raw_lines[0])-1):
        col=[]
        for l in raw_lines:
            col+=l[i]
        #print(f"processed_cols: {processed_cols}")
        processed_cols.append(col)
#print(f"processed_cols: {processed_cols}")

flattened_cols=[]
for col in processed_cols:
    flat_col=""
    for c in col:
        if c!=' ':
            flat_col+=c
    #flattened_cols.append([c for c in col])
    flattened_cols.append(flat_col)
print(f"flattened cols: {flattened_cols}")

solutions=[]
for col in flattened_cols:
    if col=='':
        solutions.append(solution)
    elif col[-1] in ['+','*']:
        operation=col[-1]
        solution=int(col[:-1])
    else: 
        solution=calculate(solution, operation, col)
solutions.append(solution)

print(f"solutions: {solutions}")

final_solution=0
for sol in solutions:
    final_solution+=int(sol)
print(f"the total is {final_solution}")


"""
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
"""