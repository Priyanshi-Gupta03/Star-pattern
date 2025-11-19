x=65,n=6
for i in range(0,6):
    for j in range(i,n-i):
        print(" ")
    for k in range(0,i):
        print(char(x))
        x=x+1
    for l in range(1,i):
        x=x-1
        print(char(x))
    print(end="\n")