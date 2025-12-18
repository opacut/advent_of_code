def rangify(ranges):
    ranges_parsed=[]
    change=False
    for n in ranges:
        for r in ranges_parsed:
            if n[0]<r[0]:
                if n[1]<=r[0]:
                    # intervals don't connect
                    continue
                else:
                    if n[1] >= r[1]:
                        # r is contained in n entirely
                        r[0]=n[0]
                        r[1]=n[1]
                        change=True
                        break
                    else:
                        # new interval is n[0] - r[1]
                        r[0]=n[0]
                        change=True
                        break
            else:
                if n[0]<r[1]:
                    if n[1]<=r[1]:
                        # n is contained in r entirely
                        break
                    else:
                        # new interval is r[0] - n[1]
                        r[1]=n[1]
                        change=True
                        break
                else:
                    # intervals don't connect
                    continue
        else:
            #change=True
            ranges_parsed.append(n)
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
    #ranges_parsed=rangify(ranges=ranges_parsed)


range_counts=[]
print(f"{ranges_parsed}")
for rg in ranges_parsed:
    range_counts.append(rg[1]-rg[0]+1)

total_count=0
for c in range_counts:
    total_count+=c
print(f"There are {total_count} valid IDs to choose from.")
