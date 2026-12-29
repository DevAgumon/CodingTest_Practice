a, b ,c = input().split()
a, b, c = int(a), int(b), int(c)
arr = [a,b,c]

print(sum(arr))
print(sum(arr)//len(arr))
print(sum(arr)-(sum(arr)//len(arr)))