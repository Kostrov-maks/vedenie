num = 3
k=0
if num>1:
    for i in range (1,num):
        if num%i==0:
            k+=1
    if k == 2:
        result = "это простое число"
    else:
        result = "это не простое число"
else:
        result = "это не простое число"
print (k)