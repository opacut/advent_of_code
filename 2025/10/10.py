class Machine:
    def __init__(self,lights,buttons,joltages):
        self.lights=[False for l in range(len(lights))]
        self.buttons=buttons
        self.joltages=joltages
        self.on_state=lights
        #for l in lights:
    
    def __repr__(self):
        return f'Machine: lights: {self.lights}, buttons: {self.buttons}, joltages: {self.joltages}, on_state: {self.on_state}'

    def press(self, button_index):
        #print(f"pressing {self.buttons[button_index]}")
        for i in self.buttons[button_index]:
            self.lights[i]=not self.lights[i]

    def reset(self):
        self.lights=[False for l in self.lights]
        #for l in self.lights:
        #    l=False
    
    @property
    def solved(self):
        return self.lights==self.on_state


raw_lines=[]
all_machines=[]
with open("input.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        raw_lines.append(line)
        lights_str=[]
        for light in line.split(' ')[0][1:-1]:
            if light=='#':
                lights_str.append(True)
            if light=='.':
                lights_str.append(False)
        #print(f"lights_str: {lights_str}")
        buttons_str=[]
        for button in line.split(' ')[1:-1]:
            button=button[1:-1]
            buttons_str.append([int(b) for b in button.split(',')])
        #print(f"buttons_str: {buttons_str}")
        joltages_str=[int(j) for j in line.split(' ')[-1][1:-1].split(',')]
        #print(f"joltages_str: {joltages_str}")
        all_machines.append(Machine(lights=lights_str, buttons=buttons_str, joltages=joltages_str))

#print(f"raw lines: {raw_lines}")
#print("Machines:")
#print(all_machines)
#for machine in all_machines:
#    print(machine)

all_solutions={}
for machine in all_machines:
    solution=[]

    # try 1
    for button_index in range(len(machine.buttons)):
        machine.press(button_index)
        if machine.solved:
            solution.append(button_index)    
            machine.reset()
            break
        machine.reset()
    
    if not solution:
        # try 2
        for first_button_index in range(len(machine.buttons)):
            for second_button_index in range(len(machine.buttons)):
                if first_button_index==second_button_index:
                    continue
                machine.reset()
                machine.press(first_button_index)
                machine.press(second_button_index)
                if machine.solved:
                    solution.append(first_button_index)
                    solution.append(second_button_index)
                    break
            if solution:
                break
    
    if not solution:
        # try 3
        for first_button_index in range(len(machine.buttons)):
            for second_button_index in range(len(machine.buttons)):
                for third_button_index in range(len(machine.buttons)):
                    if (
                        first_button_index==second_button_index or 
                        first_button_index==third_button_index or 
                        second_button_index==third_button_index
                    ):
                        continue
                    machine.reset()
                    machine.press(first_button_index)
                    machine.press(second_button_index)
                    machine.press(third_button_index)
                    if machine.solved:
                        solution.append(first_button_index)
                        solution.append(second_button_index)
                        solution.append(third_button_index)
                        break
                if solution:
                    break
            if solution:
                break

    if not solution:
        # try 4
        for first_button_index in range(len(machine.buttons)):
            for second_button_index in range(len(machine.buttons)):
                for third_button_index in range(len(machine.buttons)):
                    for fourth_button_index in range(len(machine.buttons)):
                        if (
                            first_button_index==second_button_index or 
                            first_button_index==third_button_index or 
                            first_button_index==fourth_button_index or 
                            second_button_index==third_button_index or 
                            second_button_index==fourth_button_index or 
                            third_button_index==fourth_button_index
                        ):
                            continue
                        machine.reset()
                        machine.press(first_button_index)
                        machine.press(second_button_index)
                        machine.press(third_button_index)
                        machine.press(fourth_button_index)
                        if machine.solved:
                            solution.append(first_button_index)
                            solution.append(second_button_index)
                            solution.append(third_button_index)
                            solution.append(fourth_button_index)
                            break
                    if solution:
                        break
                if solution:
                    break
            if solution:
                break

    if not solution:
        # try 5
        for first_button_index in range(len(machine.buttons)):
            for second_button_index in range(len(machine.buttons)):
                for third_button_index in range(len(machine.buttons)):
                    for fourth_button_index in range(len(machine.buttons)):
                        for fifth_button_index in range(len(machine.buttons)):
                            if (
                                first_button_index==second_button_index or 
                                first_button_index==third_button_index or 
                                first_button_index==fourth_button_index or 
                                first_button_index==fifth_button_index or 
                                second_button_index==third_button_index or 
                                second_button_index==fourth_button_index or 
                                second_button_index==fifth_button_index or 
                                third_button_index==fourth_button_index or 
                                third_button_index==fifth_button_index or 
                                fourth_button_index==fifth_button_index
                            ):
                                continue
                            machine.reset()
                            machine.press(first_button_index)
                            machine.press(second_button_index)
                            machine.press(third_button_index)
                            machine.press(fourth_button_index)
                            machine.press(fifth_button_index)
                            if machine.solved:
                                solution.append(first_button_index)
                                solution.append(second_button_index)
                                solution.append(third_button_index)
                                solution.append(fourth_button_index)
                                solution.append(fifth_button_index)
                                break
                        if solution:
                            break
                    if solution:
                        break
                if solution:
                    break
            if solution:
                break

    if not solution:
        # try 6
        for first_button_index in range(len(machine.buttons)):
            for second_button_index in range(len(machine.buttons)):
                for third_button_index in range(len(machine.buttons)):
                    for fourth_button_index in range(len(machine.buttons)):
                        for fifth_button_index in range(len(machine.buttons)):
                            for sixth_button_index in range(len(machine.buttons)):
                                if (
                                    first_button_index==second_button_index or 
                                    first_button_index==third_button_index or 
                                    first_button_index==fourth_button_index or 
                                    first_button_index==fifth_button_index or 
                                    first_button_index==sixth_button_index or
                                    second_button_index==third_button_index or 
                                    second_button_index==fourth_button_index or 
                                    second_button_index==fifth_button_index or
                                    second_button_index==sixth_button_index or 
                                    third_button_index==fourth_button_index or 
                                    third_button_index==fifth_button_index or 
                                    third_button_index==sixth_button_index or
                                    fourth_button_index==fifth_button_index or
                                    fourth_button_index==sixth_button_index or
                                    fifth_button_index==sixth_button_index
                                ):
                                    continue
                                machine.reset()
                                machine.press(first_button_index)
                                machine.press(second_button_index)
                                machine.press(third_button_index)
                                machine.press(fourth_button_index)
                                machine.press(fifth_button_index)
                                machine.press(sixth_button_index)
                                if machine.solved:
                                    solution.append(first_button_index)
                                    solution.append(second_button_index)
                                    solution.append(third_button_index)
                                    solution.append(fourth_button_index)
                                    solution.append(fifth_button_index)
                                    solution.append(sixth_button_index)
                                    break
                            if solution:
                                break
                        if solution:
                            break
                    if solution:
                        break
                if solution:
                    break
            if solution:
                break
    
    if not solution:
        # try 6
        for first_button_index in range(len(machine.buttons)):
            for second_button_index in range(len(machine.buttons)):
                for third_button_index in range(len(machine.buttons)):
                    for fourth_button_index in range(len(machine.buttons)):
                        for fifth_button_index in range(len(machine.buttons)):
                            for sixth_button_index in range(len(machine.buttons)):
                                for seventh_button_index in range(len(machine.buttons)):
                                    if (
                                        first_button_index==second_button_index or 
                                        first_button_index==third_button_index or 
                                        first_button_index==fourth_button_index or 
                                        first_button_index==fifth_button_index or 
                                        first_button_index==sixth_button_index or
                                        first_button_index==seventh_button_index or
                                        second_button_index==third_button_index or 
                                        second_button_index==fourth_button_index or 
                                        second_button_index==fifth_button_index or
                                        second_button_index==sixth_button_index or 
                                        second_button_index==seventh_button_index or
                                        third_button_index==fourth_button_index or 
                                        third_button_index==fifth_button_index or 
                                        third_button_index==sixth_button_index or
                                        third_button_index==seventh_button_index or
                                        fourth_button_index==fifth_button_index or
                                        fourth_button_index==sixth_button_index or
                                        fourth_button_index==seventh_button_index or
                                        fifth_button_index==sixth_button_index or
                                        fifth_button_index==seventh_button_index or
                                        sixth_button_index==seventh_button_index
                                    ):
                                        continue
                                    machine.reset()
                                    machine.press(first_button_index)
                                    machine.press(second_button_index)
                                    machine.press(third_button_index)
                                    machine.press(fourth_button_index)
                                    machine.press(fifth_button_index)
                                    machine.press(sixth_button_index)
                                    machine.press(seventh_button_index)
                                    if machine.solved:
                                        solution.append(first_button_index)
                                        solution.append(second_button_index)
                                        solution.append(third_button_index)
                                        solution.append(fourth_button_index)
                                        solution.append(fifth_button_index)
                                        solution.append(sixth_button_index)
                                        solution.append(seventh_button_index)
                                        break
                                if solution:
                                    break
                            if solution:
                                break
                        if solution:
                            break
                    if solution:
                        break
                if solution:
                    break
            if solution:
                break

    all_solutions[machine]=solution


i=1
unsolved=0
final_solution=0
for value in all_solutions.values():
    if len(value)==0:
        unsolved+=1
        print(f"Machine {i}: Unknown")
    else:
        print(f"Machine {i}: {len(value)} button presses needed, for example {value}")
    #else:
    #    print(f"Machine {i}: {len_value}")
    final_solution+=len(value)
    i+=1
#print(f"all_solutions: {all_solutions}")
print(f"{unsolved} machines unsolved")
print(f"So the fewest button presses for all the machines in sum, is {final_solution}.")
"""
print("\n")
print("Machine 1:")
print(all_machines[0])
print("pressing button 1")
all_machines[0].press(button_index=1)
print("Machine 1:")
print(all_machines[0])
print("pressing button 3")
all_machines[0].press(button_index=3)
print("Machine 1:")
print(all_machines[0])
print("pressing button 5")
all_machines[0].press(button_index=5)
print("Machine 1:")
print(all_machines[0])
print("pressing button 5")
all_machines[0].press(button_index=5)
print("Machine 1:")
print(all_machines[0])
"""