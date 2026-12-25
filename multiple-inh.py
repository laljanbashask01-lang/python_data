class Father:
    def gardening(self):
        print("I love gardening")

class Mother:
    def cooking(self):
        print("I love cooking")

class Child(Father, Mother):
    def sports(self):
        print("I love sports")

# Create object
c = Child()

# Access methods from both parents
c.gardening()  # from Father
c.cooking()    # from Mother
c.sports()     # Child's own
