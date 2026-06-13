class shape:
    def __init__(self,name):
        self.name=name
    def area(self):
        raise NotImplementedError("Child classes must override area()")
    def perimeter(self):
        raise NotImplementedError("Child classes must override perimeter()")
    def describe(self):
        print(f"{self.name}:\narea={self.area()}\nperimeter={self.perimeter()}")
class circle(shape):
    def __init__(self,radius):
        super().__init__("circle")
        self.radius=radius
    def area(self):
        return 3.14159*self.radius*self.radius
    def perimeter(self):
        return 2*3.14159*self.radius
class rectriangle(shape):
    def __init__(self,length,width):
        super().__init__("rectriangle")
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
    def perimeter(self):
        return 2*(self.length+self.width)
class triangle(shape):
    def __init__(self,a,b,c):
        super().__init__("triagle")
        self.a=a
        self.b=b
        self.c=c
    def perimeter(self):
        return self.a+self.b+self.c
    def area(self):
        s=self.perimeter()/2
        return (s*(s-self.a)*(s-self.b)*(s-self.c))**0.5
try:
    s=shape("shape")
    s.describe()
except NotImplementedError as e:
    print(e)
shapes = [circle(5),rectriangle(4, 6),triangle(3, 4, 5)]
for i in shapes:
    i.describe()
