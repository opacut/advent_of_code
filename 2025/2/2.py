import re
RE_REPEAT = re.compile(r'^(.+?)\1+$')
RE_REPEAT_TWICE = re.compile(r'^(\d+)\1$')

total_ids=0
with open("input.txt") as file:
    for data in file:
        lines = data.split(",")
        #print(f"lines: {lines}")
        for line in lines:
            #print(f"line: {line}")
            inv_ids=[]
            line = line.strip()
            if not line:
                continue
            interval_start=line.split("-")[0]
            interval_stop=line.split("-")[1]
            for i in range(int(interval_start), int(interval_stop)+1):
                #print(f"looking at {i}")
                #m = RE_REPEAT_TWICE.fullmatch(str(i))
                m = RE_REPEAT.fullmatch(str(i))
                if m:
                    inv_ids.append(i)
            #print(f"{line} has {len(inv_ids)} invalid IDs, {str(inv_ids)}")
            for i in inv_ids:
                total_ids+=i
    print(f"The password is {total_ids}.")
