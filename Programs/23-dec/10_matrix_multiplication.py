a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
result = []

for i in range(len(a)):
    row = []
    for j in range(len(b[0])):
        total = 0
        for k in range(len(b)):
            total += a[i][k] * b[k][j]
        row.append(total)
    result.append(row)

for row in result:
    print(row)
