import pdb

class Point:
    def __init__(self, x, y):
        self.x=x
        self.y=y
        self.occuppied=False
        self.accessible=False
    
    def fill(self):
        self.occuppied=True
    
    def __str__(self):
        return '@' if self.occuppied else '-'
        #return str(self.x)+', '+str(self.y)
    
class Grid:
    def __init__(self, width, height):
        #for i in range(length):
        #    for j in range(width):
        #        self.points[i][j]
        self.width=width
        self.height=height
        self.grid=[[Point(x=i,y=j) for j in range(height)] for i in range(width)]
    
    def __str__(self):
        output=""
        for i in range(len(self.grid)):
            output+=str([str(p) for p in self.grid[i]])
            output+="\n"
        return output
    
    def populate_line(self, idx, line):
        #print(f"Populating with line {line}")
        l = self.grid[idx]
        for i in range(len(line)):
            if line[i]=='@':
                l[i].fill()

    def get_neighbors_values(self, x, y):
        #print(f"height: {self.height}, width: {self.width}")
        pt=self.grid[x][y]
        neighbors=[]
        n = False if x==0 else self.grid[x-1][y].occuppied
        ne = False if x==0 or y==self.width-1 else self.grid[x-1][y+1].occuppied
        e = False if y==self.width-1 else self.grid[x][y+1].occuppied
        se = False if x==self.height-1 or y==self.width-1 else self.grid[x+1][y+1].occuppied
        s = False if x==self.height-1 else self.grid[x+1][y].occuppied
        sw = False if x==self.height-1 or y==0 else self.grid[x+1][y-1].occuppied 
        w = False if y==0 else self.grid[x][y-1].occuppied
        nw = False if x==0 or y==0 else self.grid[x-1][y-1].occuppied
        neighbors.append(n)
        neighbors.append(ne)
        neighbors.append(e)
        neighbors.append(se)
        neighbors.append(s)
        neighbors.append(sw)
        neighbors.append(w)
        neighbors.append(nw)
        #print(f"Neighbors for [{x},{y}]: {neighbors}")
        result=[]
        for n in neighbors:
            if n:
                result.append(n)
        return result
    
    def update_grid(self):
        for i in self.grid:
            for point in i:
                if point.occuppied:
                    neighbors=self.get_neighbors_values(point.x, point.y)
                    if len(neighbors)<4:
                        point.accessible=True
    
    def accessible_points(self):
        result=[]
        for i in self.grid:
            for point in i:
                if point.accessible:
                    result.append(point)
        #return len(result)
        return result
    
    def remove_accessible(self):
        result_count=0
        for i in self.grid:
            for point in i:
                if point.accessible:
                    point.accessible=False
                    point.occuppied=False
                    result_count+=1
        return result_count

file_name="input.txt"

with open(file_name) as f:
    height=0
    for line in f:
        width=len(line)
        height+=1    
    #pdb.set_trace()
    #width=len(f)
    #height=len(f[0])
    grid = Grid(width=width, height=height)
    #print(grid)

with open(file_name) as f:
    idx=0
    for line in f:
        line = line.strip()
        grid.populate_line(idx=idx, line=line)
        idx+=1
    #print(grid)

game_start=True  
update_count=0
total_count=0
while game_start or update_count>0:
    game_start=False
    update_count=0
    grid.update_grid()
    update_count = grid.remove_accessible()
    total_count+=int(update_count)
    print(f"{update_count} papers removed.")
print(f"There are {total_count} rolls of paper in our possession.")

#grid.update_grid()
#print(f"There are {str(grid.accessible_count())} accessible rolls of paper.")
#acc=grid.accessible_points()
#print(f"There are {str(len(acc))} accessible rolls of paper.")
#for p in acc:
#    print(f"[{p.x},{p.y}]")

#print(total)
