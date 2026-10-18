def plus(a,b):
    return a+b
def minus(a,b):
    return a-b
def ymn(a,b):
    return a*b
def delen(a,b) :
    return a/b

a = int(input("введите число 1:"))
b = int(input("введите число 2:"))
c = input("введите тип операции:")
if c =="+":
    print(plus(a,b))
if c =="-":
    print(minus(a,b))
if c =="*":
    print(ymn(a,b))
if c =="/":
    print(delen(a,b))


