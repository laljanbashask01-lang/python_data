try:
    a = int(input())
    b = int(input())
    c = a + b
    d = a * b
    e = a / b
    f = a - b
except Exception as ex:
    print(ex)
    f = None   # <-- set f to something in case of error
else:
    print(c, d, e, f)
finally:
    print(c)
    print(d)
    print(f)   # <-- now safe to print f
    print("ok")
