def add(*arg):

    s = sum(arg)
    print(s)
    print(arg[1])

add(1,2,3)


def cal(**kwargs):
    print(kwargs)

cal(sum = 2, mul = 3)

class Car:
    def __init__(self, **kg):
        # get() works like square brackets [] for accessing a dictionary value.
        # The benefit of get() is that if the key does not exist in the dictionary,
        # it does not raise a KeyError; instead, it returns None by default.
        # self.make = kg["make"]
        self.make = kg.get("make")
        self.model = kg.get("model")
my_car = Car(make="Maruti", model = "Classic")
print(my_car.model)