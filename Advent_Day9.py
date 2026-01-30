import sys
sys.set_int_max_str_digits(0)
with open('/home/teodora/Downloads/advent9.txt', 'r') as f:
    file_contents = f.read().strip()

s = file_contents
disk = []
file_id = 0
files = {}

i = 0
while i < len(s):
    length = int(s[i])
    if i % 2 == 0:
        start = len(disk)
        for _ in range(length):
            disk.append(file_id)
        files[file_id] = (start, length)
        file_id += 1
    else:
        for _ in range(length):
            disk.append(".")
    i += 1

max_id = file_id - 1
for fid in range(max_id, -1, -1):
    start, length = files[fid]
    i = 0
    while i < start:
        if disk[i] == ".":
            j = i
            while j < len(disk) and disk[j] == ".":
                j += 1
            if j - i >= length:
                for k in range(start, start + length):
                    disk[k] = "."
                for k in range(length):
                    disk[i + k] = fid
                files[fid] = (i, length)
                break
            i = j
        else:
            i += 1

checksum = 0
for i in range(len(disk)):
    if disk[i] != ".":
        checksum += i * disk[i]

print(checksum)
