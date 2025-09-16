n = 5
for i in range(n):
    if i==0 or i==n-1:
        for j in range(n):
            print("*", end=" ")
    else:
        for j in range(2):
            print("*", end=" ")
    print()
print()