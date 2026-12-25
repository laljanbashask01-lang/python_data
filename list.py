class library:
    def __init__(self,b,nof):
        self._books=b
        self._noofnooks=nof
    def show(self):
        c=0
        for i in range(len(self._books)):
            for j in range(i+1,len(self._books)):
                if(self._books[i]==self._books[j]):
                    c+=1
            print(f"the book is{self._books[j]} and count is {c}")
            c=0
b=['a','b','c','d','e','f','a','b']
c=library(b,4)
c.show()