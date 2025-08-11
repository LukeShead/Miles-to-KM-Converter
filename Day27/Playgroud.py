def add(num, num2 , **kwargs):
    num = 0
    for i in kwargs:
        num += i
    return num


class Car:

    def __init__(self, **kw):
        self.make = kw["make"]
        self.model = kw["model"]

my_car = Car(make="nissan", model="gt-r")

#print(my_car.make)