import math
def euclidean_distance(a, b):
    return math.sqrt(((a.x-b.x)**2)+((a.y-b.y)**2)+((a.z-b.z)**2))

def find_closest(boxes, box):
    result=object
    shortest=0
    for b in boxes:
        dist=euclidean_distance(box,b)
        if dist==0:
            continue
        if shortest==0:
            shortest=dist
            result=b
        else:
            if dist<shortest:
                result=b
    return b
        

class Circuitry:
    def __init__(self):
        self.circuits=[]
    
    def circuit_lengths(self):
        if len(self.circuits)==0:
            return [0]
        else:
            return [len(circuit.nodes) for circuit in self.circuits]

    def rebuild_circuitry(self):
        new_circuitry=[]
        for circuit in self.circuits:
            if len(new_circuitry)==0:
                new_circuitry.append(circuit)
                continue
            else:
                processed=False
                for node in circuit.nodes:
                    if processed:
                        break
                    for new_circuit in new_circuitry:
                        if node in new_circuit.nodes:
                            for n in circuit.nodes:
                                if n not in new_circuit.nodes:
                                    new_circuit.nodes.append(n) 
                            processed=True
                            break
                else:
                    if not processed:
                        new_circuitry.append(circuit)
        self.circuits=new_circuitry


    def add_connection(self, connection):
        debug=False
        if self.circuits:
            for circuit in self.circuits:
                if connection.a in circuit.nodes:
                    if connection.b not in circuit.nodes:
                        circuit.add_node(connection.b)
                    break
                elif connection.b in circuit.nodes:
                    if connection.a not in circuit.nodes:
                        circuit.add_node(connection.a)
                    break
            else:
                self.circuits.append(Circuit(a=connection.a,b=connection.b))
        else:
            self.circuits.append(Circuit(a=connection.a,b=connection.b))
        self.rebuild_circuitry()
            

class Circuit:
    def __init__(self,a,b):
        self.nodes=[]
        self.nodes.append(a)
        self.nodes.append(b)
    
    def add_node(self, node):
        self.nodes.append(node)
    
    def __repr__(self):
        return str(self.nodes)



class Connection:
    def __init__(self, a,b):
        self.a=a
        self.b=b 


class JunctionBox:
    def __init__(self, x,y,z):
        self.x=x
        self.y=y
        self.z=z
        self.matrix={}
        self.closest=None
        self.closest_distance=None

    def __str__(self):
        return str([str(self.x),str(self.y),str(self.z)])
    
    def __repr__(self):
        return str([self.x,self.y,self.z])

    def construct_adjacency_matrix(self, boxes):
        for box in boxes:
            dist = euclidean_distance(self,box)
            if dist>0:
                self.matrix[box]=dist
    
    def calculate_closest(self):
        res=[]
        res_dist=0
        for box, distance in self.matrix.items():
            if res==[]:
                res=box
                res_dist=distance
            elif distance>0:
                if self.matrix[box]<res_dist:
                    res=box
                    res_dist=distance
        self.closest=res
        self.closest_distance=res_dist

    def remove_from_matrix(self, junction):
        del self.matrix[junction]
    

boxes = []
with open("input.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        boxes.append(JunctionBox(x=int(line.split(',')[0]),y=int(line.split(',')[1]),z=int(line.split(',')[2])))


for b in boxes:
    b.construct_adjacency_matrix(boxes=boxes)
    b.calculate_closest()


circuitry=Circuitry()
i=0
print(f"[len(circuit.nodes) for circuit in circuitry.circuits] : {[len(circuit.nodes) for circuit in circuitry.circuits]}")
while circuitry.circuit_lengths()[0]<1000:
    print(f"Iteration number {i}")
    i+=1
    shortest=None
    a=None
    b=None
    for box in boxes:
        if shortest==None:
            shortest=box.closest_distance
            a=box
            b=box.closest
        elif box.closest_distance<shortest:
            shortest=box.closest_distance
            a=box
            b=box.closest
    circuitry.add_connection(Connection(a=a,b=b))
    a.remove_from_matrix(b)
    b.remove_from_matrix(a)
    a.calculate_closest()
    b.calculate_closest()

circ_lenghts=[len(circuit.nodes) for circuit in circuitry.circuits]
print(f"Circuits' lengths: {circ_lenghts}")
print(f"Circuits length: {len([len(circuit.nodes) for circuit in circuitry.circuits])}")
print(f"Last ones were a: {a} and b: {b}")
print(f"Multiplying their xs yields {a.x*b.x}")
