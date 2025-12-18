def _rangify(ranges):
    #print(f"ranges: {ranges}")
    ranges_parsed=[]
    change=False
    #for ingredient_id in ids_raw:
        #if not ingredient_id:
        #    continue
    for rg in ranges:
        #rg_int=[int(rg.split('-')[0]), int(rg.split('-')[1])]
        #print(f"RG: {rg}")
        for rg_already_parsed in ranges_parsed:
            if rg[1]<rg_already_parsed[0]:
                # the whole interval is smaller.
                ranges_parsed.append(rg)
                #continue
            elif rg[0]>rg_already_parsed[1]:
                # the whole interval is bigger.
                ranges_parsed.append(rg)
                #continue
            elif rg[0]==rg_already_parsed[1]:
                # the interval CONNECTS and EXPANDS
                rg_already_parsed[1]=rg[1]
                change=True
                #break
            elif rg[1]==rg_already_parsed[0]:
                # the interval CONNECTS and EXPANDS
                rg_already_parsed[0]=rg[0]
                change=True
                #break
            elif rg[0]>=rg_already_parsed[0]:
                # the interval is contained, OR it is bigger
                rg_already_parsed[1]=max([rg_already_parsed[1], rg[1]])
                change=True
                #break
            elif rg[1]<=rg_already_parsed[1]:
                # the interval is contained, OR it is bigger
                rg_already_parsed[1]=max([rg_already_parsed[0], rg[0]])
                change=True
                #break
        #else:
            #ranges_parsed.append(rg)
            #change=True
    return ranges_parsed, change

def rangify(ranges):
    #print(f"ranges: {ranges}")
    ranges_parsed=[]
    change=False
    #for ingredient_id in ids_raw:
        #if not ingredient_id:
        #    continue
    for rg in ranges:
        #rg_int=[int(rg.split('-')[0]), int(rg.split('-')[1])]
        #print(f"RG: {rg}")
        for rg_already_parsed in ranges_parsed:
            if rg[1]<rg_already_parsed[0]:
                # the whole interval is smaller.
                continue
            if rg[0]>rg_already_parsed[1]:
                # the whole interval is bigger.
                continue
            if rg[0]==rg_already_parsed[1]:
                # the interval CONNECTS and EXPANDS
                rg_already_parsed[1]=rg[1]
                change=True
                break
            if rg[1]==rg_already_parsed[0]:
                # the interval CONNECTS and EXPANDS
                rg_already_parsed[0]=rg[0]
                change=True
                break
            if rg[0]>=rg_already_parsed[0]:
                # the interval is contained, OR it is bigger
                rg_already_parsed[1]=max([rg_already_parsed[1], rg[1]])
                change=True
                break
            if rg[1]<=rg_already_parsed[1]:
                # the interval is contained, OR it is bigger
                rg_already_parsed[1]=max([rg_already_parsed[0], rg[0]])
                change=True
                break
        else:
            ranges_parsed.append(rg)
            #change=True
    return ranges_parsed, change

all_text=""
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        all_text+=line+"\n"


parsed_input=all_text.split('\n\n')
ranges_raw=parsed_input[0].split('\n')


    #print(f"{rg_tup}")
        #if int(ingredient_id)>=int(str(rg.split('-')[0])) and int(ingredient_id)<=int(str(rg.split('-')[1])):
        #    total_fresh+=1
        #    break
#print(f"There are a total of {total_fresh} fresh ingredients")
#print(f"Ranges raw: {ranges_raw}")
ranges_parsed=[[int(rg.split('-')[0]), int(rg.split('-')[1])] for rg in ranges_raw]
#print(f"Ranges parsed: {ranges_parsed}")

game_start=True  
change=False
#total_count=0
while game_start or change:
    game_start=False
    ranges_parsed, change =rangify(ranges=ranges_parsed)
    #print(f"Ranges parsed: {ranges_parsed}")
    #print(f"{ranges_parsed_a_second_time}")


range_counts=[]
for rg in ranges_parsed:
    range_counts.append(rg[1]-rg[0]+1)
#print(f"Range counts are {range_counts}.")
#range_counts=[]
#for rg in ranges_parsed_a_second_time:
#    range_counts.append(rg[1]-rg[0]+1)
#print(f"Range counts are {range_counts}.")

total_count=0
for c in range_counts:
    total_count+=c
print(f"There are {total_count} valid IDs to choose from.")

#total_count=0
#for c in range_counts:
#    total_count+=c
#print(f"There are {total_count} valid IDs to choose from.")