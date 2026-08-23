# created a simple program to count the number of cars in a garage 

def count_cars(garage):
    return len(garage)

def is_garage_full(garage, max_capacity):
    if len(garage) >= max_capacity:
        return True
    else:
        return False