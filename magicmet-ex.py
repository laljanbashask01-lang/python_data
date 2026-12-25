class subject:
    def __init__(self,name,pages,color):
        self.names=name
        self.pages=pages
        self.color=color
    def __str__(self):
        return "it is also for checking"
    def check(self):
        print("checking confirmation")
    def __new__(self,name,pages,color):
        print("it is first calling")
book=subject('maths',20,'green')
print(book)