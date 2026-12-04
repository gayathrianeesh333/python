f1 = open("file1.txt", "r")
f2 = open("file2.txt", "w")

for i, line in enumerate(f1):
    if i % 2 == 0:
        f2.write(line)

f1.close()
f2.close()

print("Odd lines copied successfully")
