class A:
    def __init__(self, a):
        self.a = a
    def __lt__(self, other):
        if self.a<other.a:
            print( "ob1 is less than obj2")
            return True
        else:
            print("ob2 is less than obj1")
            return False
    def __eq__(self, other):
        if self.a == other.a:
            return "Both are equal"
        else:
            return "Not equal"
        
obj1 = A(2)
obj2 = A(3)
print(obj1<obj2)

obj3 = A(5)
obj4 = A(5)
print(obj3 == obj4)

