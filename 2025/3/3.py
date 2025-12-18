class Battery:
    def __init__(self, value):
        self.value=value

    def __str__(self):
        return str(self.value)
    
    def __gt__(self, other):
        if isinstance(other, Battery):
            return self.value > other.value
        return NotImplemented
    
class Bank:
    def __init__(self, batteries):
        self.batteries=[]
        for i in batteries:
            self.batteries.append(Battery(value=int(i)))
        self.batteries.append(Battery(value=0))
    
    def get_joltage(self):
        total_joltage=""
        operating_index=0
        for i in range(1,12):    
            #print(f"the whole thing is {[b.value for b in self.batteries]}.")
            subindex=12-i
            #print(f"subindex: {subindex}")
            #print(f"operating on {[b.value for b in self.batteries[operating_index:-subindex]]}")
            max_digit=max(self.batteries[operating_index:-subindex])
            operating_index=self.batteries.index(max_digit)+1
            #print(f"choosing {max_digit} with index {operating_index}.")
            total_joltage+=str(max_digit)
        #max_index=self.batteries.index(max_digit)
        #second_max=max(self.batteries[max_index+1:])
        #return int(str(max_digit)+str(second_max))
        return total_joltage

    def _get_joltage(self):
        total_joltage=""
        operating_index=0
        batteries_copy=self.batteries
        batteries_copy+="0"
        for i in range(1,12):    
            print(f"the whole thing is {batteries_copy}.")
            subindex=12-i
            print(f"subindex: {subindex}")
            print(f"operating on {batteries_copy[operating_index:-subindex]}")
            max_digit=max(batteries_copy[operating_index:-subindex])
            operating_index=batteries_copy.index(max_digit)+1
            print(f"choosing {max_digit} with index {operating_index}.")
            total_joltage+=str(max_digit)
        #max_index=self.batteries.index(max_digit)
        #second_max=max(self.batteries[max_index+1:])
        #return int(str(max_digit)+str(second_max))
        return total_joltage
    

with open("input.txt") as file:
    banks = []
    total_joltage=0
    for line in file:
        line = line.strip()
        if not line:
            continue
        bank=Bank(batteries=line)
        banks.append(bank)
        joltage=bank.get_joltage()
        #print(f"In {[b.value for b in bank.batteries]}, the joltage is {joltage}")
        total_joltage+=int(joltage)
    print(f"The total joltage is {total_joltage}.")

