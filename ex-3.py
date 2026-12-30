r = int(input("Enter rows: "))
c = int(input("Enter columns: "))

print("Enter matrix elements:")
nums = []
while len(nums) < r * c:
    for x in input().split():
        nums.append(int(x))

X = []
k = 0
for i in range(r):
    row = []
    for j in range(c):
        row.append(nums[k])
        k += 1
    X.append(row)

print("Transpose:")
for j in range(c):
    row = []
    for i in range(r):
        row.append(X[i][j])
    print(row)
