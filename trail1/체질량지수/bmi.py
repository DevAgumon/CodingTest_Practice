h, w = map(int,input().split())

b = w/(h/100)**2 
b = int(b)

print(b)
if b>25 :
     print("Obesity")