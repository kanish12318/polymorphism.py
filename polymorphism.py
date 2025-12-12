class square:
    def __init__(self,side):
        self.side=side
    def area(self):
        print("my area is:",self.side**2)
class circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
            print("my area is :",22/7*self.radius**2)
mysquare=square(5)
mycircle=circle(18)
for shape in (mysquare,mycircle):
    shape.area()