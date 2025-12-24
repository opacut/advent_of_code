from itertools import permutations


class City:
    def __init__(self,name):
        self.name=name

class Route:
    def __init__(self, city_a, city_b, distance):
        self.city_a=city_a
        self.city_b=city_b
        self.distance=distance
    
class Map:
    def __init__(self):
        self.routes=[]
        self.cities=[]
        self.shortest=None
        self.longest=None
    
    def city_known(self, name):
        return name in [c.name for c in self.cities]

    def get_city(self, name):
        if self.city_known(name=name):
            return [c for c in self.cities if c.name==name][0]

    def parse_route(self, route_string):
        distance=int(route_string.split(' = ')[1])
        city_a_name=route_string.split(' = ')[0].split(' to ')[0]
        if not self.city_known(name=city_a_name):
            city_a=City(city_a_name)
            self.cities.append(city_a)
        else:
            city_a=self.get_city(name=city_a_name)
        city_b_name=route_string.split(' = ')[0].split(' to ')[1]
        if not self.city_known(name=city_b_name):
            city_b=City(city_b_name)
            self.cities.append(city_b)
        else:
            city_b=self.get_city(name=city_b_name)
        self.routes.append(Route(city_a=city_a,city_b=city_b,distance=distance))
        
    def get_distance(self, city_a, city_b):
        for route in self.routes:
            if (city_a in [route.city_a, route.city_b]) and (city_b in [route.city_a, route.city_b]): 
                return route.distance
    
    def solve_shortest(self):
        shortest=0
        for perm in permutations(self.cities, len(self.cities)):
            distance=0
            for i in range(len(perm)-1):
                distance+=self.get_distance(perm[i],perm[i+1])
            if distance < shortest or shortest==0:
                shortest=distance
        self.shortest = shortest

    def solve_longest(self):
        longest=0
        for perm in permutations(self.cities, len(self.cities)):
            distance=0
            for i in range(len(perm)-1):
                distance+=self.get_distance(perm[i],perm[i+1])
            if distance > longest:
                longest=distance
        self.longest = longest

    @property
    def longest_route_length(self):
        if not self.longest:
            self.solve_longest()
        return self.longest

    @property
    def shortest_route_length(self):
        if not self.shortest:
            self.solve_shortest()
        return self.shortest

city_map=Map()
with open("input.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        city_map.parse_route(line)

print("Loaded. Routes are:")
for r in city_map.routes:
    print(f"{r.city_a.name} to {r.city_b.name} = {r.distance}")
print(f"There are {len(city_map.cities)} cities")
print(f"That is {len(list(permutations(city_map.cities, len(city_map.cities))))} possible routes.")
print(f"And the shortest path is {city_map.shortest_route_length}")
print(f"And the longest path is {city_map.longest_route_length}")