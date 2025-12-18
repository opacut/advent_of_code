raw_lines=[]
with open("example.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        #print(line)
        raw_lines.append(list(line))

print(f"raw lines: {raw_lines}")
split_count=0
#for line in raw_lines:
for i in range(len(raw_lines)):
    #print("new line")
    if 'S' in raw_lines[i]:
        print("S found")
        continue
    for j in range(len(raw_lines[i])):

    #for c in raw_lines[i]:
        #if c=='^':
            #print("splitter found")
        #if raw_lines[raw_lines.index(line)-1][line.index(c)] in ('S', '|'):
        if raw_lines[i-1][j] in ('S','|'):
            if raw_lines[i][j]=='^':
                print("splitting!")
                split_count+=1
                if raw_lines[i][j-1]=='.':
                    raw_lines[i][j-1]='|'
                if raw_lines[i][j+1]=='.':
                    raw_lines[i][j+1]='|'
            else:
                raw_lines[i][j]='|'
            print("beam continues")
for i in range(len(raw_lines)):
    print(raw_lines[i])
print(f"Beam was split {split_count} times.")
#print(f"raw lines: {raw_lines}")