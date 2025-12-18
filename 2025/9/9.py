import math

def calculate_rect_size(a,b):
    x_size=abs(a.x-b.x)+1
    y_size=abs(a.y-b.y)+1
    return x_size*y_size


class RedTile:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __repr__(self):
        return str(self.x)+','+str(self.y)
    

all_tiles=[]
raw_lines=[]
with open("input.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        raw_lines.append(line)
        all_tiles.append(RedTile(x=int(line.split(',')[0]),y=int(line.split(',')[1])))
print(f"raw lines: {raw_lines}")
print(f"all_tiles: {all_tiles}")

largest_rect=0
for tile_one in all_tiles:
    for tile_two in all_tiles:
        rect_size=calculate_rect_size(tile_one,tile_two)
        if rect_size>largest_rect:
            largest_rect=rect_size
print(f"largest rect size is {largest_rect}")
    

