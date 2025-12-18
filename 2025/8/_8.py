import math
def euclidean_distance(a, b):
    return math.sqrt(((a.x-b.x)**2)+((a.y-b.y)**2)+((a.z-b.z)**2))

def find_closest(boxes, box):
    result=object
    #result_distance=euclidean_distance(boxes[0],boxes[1])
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

    def rebuild_circuitry(self):
        print("\n")
        print("Rebuilding circuitry")
        print("Circuitry:")
        for c in self.circuits:
            print(c)
        new_circuitry=[]
        for circuit in self.circuits:
            if len(new_circuitry)==0:
                new_circuitry.append(circuit)
                continue
            else:
                for node in circuit.nodes:
                    for new_circuit in new_circuitry:
                        if node in new_circuit.nodes:
                            print("joining")
                            in_new=set(new_circuit.nodes)
                            print(f"in_new: {in_new}")
                            in_old=set(circuit.nodes)
                            print(f"in_old: {in_old}")
                            new_circuit=circuit.nodes+list(in_new-in_old)
                            print(f"list(in_new-in_old): {circuit.nodes+list(in_new-in_old)}")
                            break
                else:
                    new_circuitry.append(circuit)
        self.circuits=new_circuitry
        print("Circuitry rebuilt")
        print("Circuitry:")
        for c in self.circuits:
            print(c)
        print("\n")
                #for new_circuit in new_circuitry:
                #    for node in circuit.nodes:
                #        if node in new_circuit.nodes:
                #            in_new=set(new_circuit)
                #            in_old=set(circuit.nodes)
                #            for n in in_new - in_old:
                #                new_circuit.append(n)
                #            break
                
            #for i in range(self.circuits):
            #    if i==self.circuits.index(circuit):
            #        continue
                #if i+1==len(circuits):
                #    continue
            #    if circuit.a in circuits[i].nodes:
            #        if circuit.b not in circuits[i].nodes:


    def add_connection(self, connection):
        debug=False
        if connection.a.x==862 and connection.b.x==984:
            print("Debug that mofo")
            debug=True
        if self.circuits:
            for circuit in self.circuits:
                if connection.a in circuit.nodes:
                    if debug:
                        print(f"If connection.a in circuit.nodes. connection.a is {connection.a}, connection.b is {connection.b}. Circuit.nodes is {circuit.nodes}.")
                    if connection.b not in circuit.nodes:
                        circuit.add_node(connection.b)
                    break
                elif connection.b in circuit.nodes:
                    if debug:
                        print(f"If connection.b in circuit.nodes. connection.a is {connection.a}, connection.b is {connection.b}. Circuit.nodes is {circuit.nodes}.")
                    if connection.a not in circuit.nodes:
                        circuit.add_node(connection.a)
                    break
            else:
                if debug:
                    print(f"Adding a new circuit. connection.a is {connection.a}, connection.b is {connection.b}. Circuit.nodes is {circuit.nodes}.")
                    print("Circuitry:")
                    for circuit in self.circuits:
                        print(circuit)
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
        #res = self.matrix[0]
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
        #return res,res_dist
        self.closest=res
        self.closest_distance=res_dist

    def remove_from_matrix(self, junction):
        #self.matrix.remove(junction)
        del self.matrix[junction]
    

boxes = []
with open("example.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        boxes.append(JunctionBox(x=int(line.split(',')[0]),y=int(line.split(',')[1]),z=int(line.split(',')[2])))

print(boxes)

print(f"Building for {boxes[0]}")
print(f"Initial state: {boxes[0].matrix}")
for b in boxes:
    b.construct_adjacency_matrix(boxes=boxes)
    b.calculate_closest()
print(f"After construction: {boxes[0].matrix}")

#print(f"For boxes[0], the closest is {boxes[0].get_closest()}")
print(f"For boxes[0], the closest is {boxes[0].closest}")
print(f"And it is {boxes[0].closest_distance}")

circuitry=Circuitry()
#i=0
for i in range(10):
    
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
    print(f"Found the shortest pair: {a} and {b}, distance {shortest}.")
    circuitry.add_connection(Connection(a=a,b=b))
    a.remove_from_matrix(b)
    b.remove_from_matrix(a)
    a.calculate_closest()
    b.calculate_closest()
print(f"Circuitry:")
c_print= [circuit for circuit in circuitry.circuits]
for c in c_print:
    print(c)
#print(f"Circuitry: {}")
print(f"Circuits' lengths: {[len(circuit.nodes) for circuit in circuitry.circuits]}")
print(f"Circuits length: {len([len(circuit.nodes) for circuit in circuitry.circuits])}")