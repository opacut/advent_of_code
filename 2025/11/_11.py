class Rack:
    def __init__(self):
        self.servers=[]
        self.connections=[]
    
    def connect(self, server_a, server_b):
        #print(f"connecting {server_a.name} and {server_b.name}")
        #server_a.connections.append(server_b)
        self.connections.append(Connection(server_from=server_a, server_to=server_b))

    def get_server_by_name(self, name):
        #print(f"getting server {name}")
        if name not in [server.name for server in self.servers]:
            return None
        return [server for server in self.servers if server.name==name][0]
    
    def server_inputs(self, server):
        return [conn for conn in self.connections if conn.server_to==server]

    def server_outputs(self, server):
        return [conn for conn in self.connections if conn.server_from==server]

    def absorb(self, server):
        incoming_connections=[c for c in self.connections if c.server_to==server]
        outgoing_connections=[c for c in self.connections if c.server_from==server]
        for i_c in incoming_connections:
            # prepoj to s kazdou outgoing
            for o_c in outgoing_connections:
                #vezmi ten vertex odkial ide, teda i_c.server_from

                #vytvor prepojenie s o_c.server_to
                self.connections.append(Connection(server_from=i_c.server_from, server_to=o_c.server_to))
                self.connections.remove(o_c)
            self.connections.remove(i_c)
    
    @property
    def unsolved(self):
        return len([conn for conn in self.connections if conn.server_from.name!='you' and conn.server_to.name!='out'])!=0

    def cut_unreachables(self):
        servers_cut=1
        while servers_cut!=0:
            servers_cut=0
            for server in self.servers:
                if len(self.server_inputs(server=server))==0:
                    if not server.name=='you':
                        print(f"Removing server {server.name}")
                        self.servers.remove(server)
                        for connection in self.server_outputs(server):
                            self.connections.remove(connection)
                        servers_cut+=1
    def solve(self):
        self.cut_unreachables()
        start=self.get_server_by_name(name='you')
        end=self.get_server_by_name(name='out')
        print("Starting to solve.")
        print("Connections:")
        for c in self.connections:
            print(f"[{c.server_from.name}, {c.server_to.name}]")
        # pick a vertex connected to out
        while self.unsolved:
            for server_connected_to_out in [c.server_from for c in self.connections if c.server_to==end]:
                print(f"processing server {server_connected_to_out.name}")
                #if server_connected_to_out not in self.servers:
                #    continue
                if server_connected_to_out==start:
                    print(f"server is connected to start")
                    continue
                #print(f"processing inputs {[c.server_from.name for c in self.server_inputs(server=server_connected_to_out)]}")
                for input_server in [c.server_from for c in self.server_inputs(server=server_connected_to_out)]:
                #print(f"processing inputs {[s.name for s in self.connections}")
                #for input_server in [c.server_from for c in self.server_inputs(server=server_connected_to_out)]:
                    #for input_server in [c.server_from for c in self.get_]
                    #print(f"connecting servers {input_server.name} and {end.name}")
                    #self.connect(server_a=input_server, server_b=end)
                    for output_server in [c.server_to for c in self.server_outputs(server=server_connected_to_out)]:
                        print(f"connecting servers {input_server.name} and {end.name}")
                        self.connect(server_a=input_server, server_b=output_server)
                    #print(f"connecting servers {output_server.name} and {}")
                print(f"removing server {server_connected_to_out.name}")
                #self.servers.remove(server_connected_to_out)
                print(f"servers: {[s.name for s in self.servers]}")
                for connection_to_delete in [conn for conn in self.server_outputs(server=server_connected_to_out)]:#self.connections if conn.server_from==server_connected_to_out]:
                    self.connections.remove(connection_to_delete)
                for connection_to_delete in [conn for conn in self.server_inputs(server=server_connected_to_out)]:#self.connections if conn.server_to==server_connected_to_out]:
                    self.connections.remove(connection_to_delete)
                print("Connections:")
                for c in self.connections:
                    print(f"[{c.server_from.name}, {c.server_to.name}]")

class Connection:
    def __init__(self, server_from, server_to):
        self.server_from=server_from
        self.server_to=server_to


class Server:
    def __init__(self, name, connections_strings):
        self.name=name
        # necessary?
        self.connections=[]
        self.connections_strings=connections_strings

    
raw_lines=[]
rack = Rack()
with open("input.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        raw_lines.append(line)
        rack.servers.append(Server(name=line.split(':')[0],connections_strings=line.split(':')[1].split(' ')[1:]))

#print(raw_lines)
if not rack.get_server_by_name(name='out'):
    rack.servers.append(Server(name='out', connections_strings=''))
#for server in rack.servers:
#    print(f"Server {server.name} with connections strings {server.connections_strings}")
print([s.name for s in rack.servers])

print(f"connecting servers now")
for server in rack.servers:
    for s_name in server.connections_strings:
        rack.connect(server, rack.get_server_by_name(s_name))

#print("\n")
print(f"All connected.")
for server in rack.servers:
    print(f"Server: {server.name}, connections: {[s.server_to.name for s in rack.server_outputs(server)]}")

print("\n")
print(f"Cutting unreachables.")
rack.cut_unreachables()
for server in rack.servers:
    print(f"Server: {server.name}, connections: {[s.server_to.name for s in rack.server_outputs(server)]}")

print("\n")
print("solving rack")
# solve Rack
rack.solve()
for server in rack.servers:
    #print("Connections:")
    #for c in rack.connections:
    #    print(f"[{c.server_from.name}, {c.server_to.name}]")
    print(f"Server: {server.name}, connections: {[s.server_to.name for s in rack.server_outputs(server)]}")

print(f"There are a total of {len(rack.connections)} ways to connect the servers.")
# it should be less than 625