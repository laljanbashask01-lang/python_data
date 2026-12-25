def Fun(age,name='basha'):
    return("the persopn age is {} and name is {}".format(age,name))
print(Fun(20))
#def arg(*args,**kwargs): # position argument and keyword argument
 #   print(args)
  #  print(kwargs)
#arg('basha','krishna')
#print(10,'hello')
l=[1,2,34,5,6,7,8]
y=lambda x:x+2
print(y(4))
#rint(list(map(even,l)))
print(list(filter(lambda x:x%2==0,l)))
print(list(map(lambda x:x%2==0,l)))



