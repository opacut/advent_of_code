def rangify(ranges):
    ranges_parsed=[]
    change=False
    for rg in ranges:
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
                #rg_already_parsed[1]=min([rg_already_parsed[0], rg[0]])
                change=True
                break
        else:
            ranges_parsed.append(rg)
    return ranges_parsed, change

all_text=""
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        all_text+=line+"\n"


parsed_input=all_text.split('\n\n')
ranges_raw=parsed_input[0].split('\n')


ranges_parsed=[[int(rg.split('-')[0]), int(rg.split('-')[1])] for rg in ranges_raw]

game_start=True  
change=False
while game_start or change:
    game_start=False
    ranges_parsed, change =rangify(ranges=ranges_parsed)


range_counts=[]
for rg in ranges_parsed:
    range_counts.append(rg[1]-rg[0]+1)

total_count=0
for c in range_counts:
    total_count+=c
print(f"There are {total_count} valid IDs to choose from.")
