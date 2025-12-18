class RotaryDial:
    def __init__(self, nums=99):
        self.current_num=50
        self.nums=nums
        self.password=0
    
    def turn(self, direction, num_steps):
        for i in range(num_steps):
            if direction=='L':
                if self.current_num==0:
                    self.current_num=99
                else:
                    self.current_num=self.current_num-1
            elif direction=='R':
                if self.current_num==99:
                    self.current_num=0
                else:
                    self.current_num=self.current_num+1
            if self.current_num==0:
                self.password+=1

dial = RotaryDial()
with open("input.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        dial.turn(direction=line[0], num_steps=int(line[1:]))
        print(f"Dial is at {dial.current_num}")
    print(f"The password is {dial.password}.")

