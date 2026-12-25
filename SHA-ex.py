import hashlib
str='SKLALJANBASHA'
hashval=hashlib.sha256(str.encode())
print(hashval)
print(hashval.hexdigest())
#do the same thing sha284 512 also
