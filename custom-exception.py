class Error(Exception):
    pass
class dobexception(Error):
    pass
year=int(input())
age=2025-year
try:
    if(age<30)& (age>20):
        print('eligible to apply job')
    else:
        raise dobexception
except dobexception:
    print('not eligible')

