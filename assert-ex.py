'''a=10
assert a==20
print('error')'''
try:
    n=int(input())
    assert n%2==0
    print('even')
except AssertionError:
    print('give the even number')
b=24
if b>12:
    print('basha')
