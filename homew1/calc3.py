pr = ""
while pr!="стоп":
    a = int(input("введите первое число:"))
    b = int(input("введите второе число:"))
    c = input("введите операцию:")
    if c=="+":
        print(a+b)
    if c=="-":
            print(a-b)
    if c=="*":
            print(a*b)
    if c=="/":
            print(a/b)
    pr = input("если хотите продолжить напишите стоп:")