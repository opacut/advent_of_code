
all_text=""
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        #if not line:
        #    total += best12(line)
        all_text+=line+"\n"

#print(f"{all_text}")

all_rgs = set()
parsed_input=all_text.split('\n\n')
ranges_raw=parsed_input[0].split('\n')
ids_raw=parsed_input[1].split('\n')
#print(f"ranges: {ranges_raw}")
#print(f"ids: {ids_raw}")
#print("Ranges loaded. Now forming a set.")
#for rg in ranges_raw:
    #print(f"{rg}:")
    #for i in range(int(rg.split('-')[0]), int(rg.split('-')[1])+1):
    #    print(f"{i}")
    #tmp_set=set(range(int(rg.split('-')[0]), int(rg.split('-')[1])+1))
    #print(f"processing: {rg}")
    #all_rgs.update(set(range(int(rg.split('-')[0]), int(rg.split('-')[1])+1)))
#print(f"{all_rgs}")
#print("Set formed. Now to check the IDs.")

total_fresh=0
for ingredient_id in ids_raw:
    if not ingredient_id:
        continue
    #if int(ingredient_id) in all_rgs:
    #    total_fresh+=1
    for rg in ranges_raw:
        if int(ingredient_id)>=int(str(rg.split('-')[0])) and int(ingredient_id)<=int(str(rg.split('-')[1])):
            total_fresh+=1
            break
print(f"There are a total of {total_fresh} fresh ingredients")
