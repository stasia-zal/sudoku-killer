from itertools import combinations
def killer(total_sum,amount):
    digits=range(1,10)
    arr=[]
    for comb in combinations(digits,amount):
        if sum(comb)==total_sum:
            arr.append(comb)
    with open('killer.txt','w') as file:
        for com in arr:
            file.write(' '.join(map(str, com)) + '\n')
    for com in arr:
        print(*com)
    if not arr:
        print("No valid combinations.")

while True:
    total=int(input('Enter sum(0 to end): '))
    am=int(input('Enter number of squares: '))
    if total==0 or am==0:
        break
    killer(total,am)

