n=1
for i in range(1, n+1):
    for j in range(i):
        print(n, end="")
if j != i-1:
    print("*", end="")
n += 2
print()
