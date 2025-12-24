import time

class Game:
    def __init__(self, seed):
        self.game=None
        self.seed=seed
        self.number=seed

    def iterate(self):
        seed=self.number
        solution=""
        head=""
        i=0
        while i < len(seed):
            head=seed[i]
            counter=1
            new_index=i+1
            for num in seed[i+1:]:
                if num==head:
                    counter+=1
                    new_index+=1
                else:
                    break
            segment=""
            segment+=head
            solution+=str(counter)
            solution+=segment
            i=new_index
        self.number=solution

seed=0
with open("input.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        seed=line

g = Game(seed=seed)

iters=50
print(f"seed is: {g.seed}")
for i in range(1,iters+1):
    start=time.perf_counter()
    print(f"Starting iteration {i}")
    g.iterate()
    elapsed=time.perf_counter()-start
    print(f"Iteration {i} took {elapsed: .1f} seconds.")
print(f"Iteration {i} is {len(g.number)} numbers.")