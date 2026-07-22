for i in range(1, 6):
    print(i)

count = 1

while count <= 5:
    print(count)
    count += 1

for i in range(1, 11):

    if i == 5:
        continue

    if i == 9:
        break

    print(i)