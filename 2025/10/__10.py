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
with open("example.txt") as file:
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
    #print("\n")
    #print(f"Taking machine: {machine}")
    #print(f"lights are {machine.lights}")
    solution=None
    #while solution==None:
    # try 1
    for button_index in range(len(machine.buttons)):
        #print(f"Pressing button {button_index}, which is {machine.buttons[button_index]}")
        machine.press(button_index)
        #print(f"now the lights are {machine.lights}.")
        if machine.solved:
            #print(f"Solution found! Press button {button_index}.")
            solution=button_index    
            machine.reset()
            break
        #print(f"resetting. Lights are {machine.lights}")
        machine.reset()
        #print(f"After reset: {machine.lights}")
    all_solutions[machine]=solution


i=1
for value in all_solutions.values():
    print(f"Machine {i}: {value}")
    i+=1
#print(f"all_solutions: {all_solutions}")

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