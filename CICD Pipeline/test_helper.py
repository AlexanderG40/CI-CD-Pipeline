# i imported helper.py to test my functions
from helper import count_cars, is_garage_full

def test_count_cars():
    my_garage = ["Toyota", "Dodge", "Ford", "Nissan"]
    assert count_cars(my_garage) == 4

    # my garage if its empty should return a value of zero
    empty_garage =[]
    assert count_cars(empty_garage) == 0

# We test the capacity of my garage depending on its max_capacity
def test_garage_capacity():
    my_garage = ["Toyota", "Dodge", "Ford", "Nissan"]

    # if the garage can only hold 4 cars, it should come back as full
    assert is_garage_full(my_garage, max_capacity=4) is True

    # This should come back as false because we only have 4 cars not 5
    assert is_garage_full(my_garage, max_capacity=5) is False