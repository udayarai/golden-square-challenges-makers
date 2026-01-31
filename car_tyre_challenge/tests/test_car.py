from lib.car import *
from lib.tyre import *
import pytest

""" 
check tyre is an instance of tyres class
"""
def test_argument_tyre_is_instance_of_tyres_class():
    car = Car()
    with pytest.raises(TypeError, match = "argument is not an instance of Tyre class"):
        car.add_tyre("rear_left")


"""
add_tyre() adds 4 tyres"
"""
def test_adds_4_tyres():
    car = Car()
    rear_left = Tyre("rear left")
    rear_right = Tyre("rear right")
    front_right = Tyre("front right")
    front_left = Tyre("front left")

    car.add_tyre(rear_left) 
    car.add_tyre(rear_right)
    car.add_tyre(front_left)
    car.add_tyre(front_right)

    assert car.car_tyre_list == [rear_left, rear_right, front_left, front_right]


"""
add_tyre() only adds 4 tyres if tyres more than 4 then error message "cannot add more than four tyres"
"""
def test_cannot_add_more_than_4_tyres():
    car = Car()
    rear_left = Tyre("rear left")
    rear_right = Tyre("rear right")
    front_right = Tyre("front right")
    front_left = Tyre("front left")
    front_right2 = Tyre("front right")

    car.add_tyre(rear_left) 
    car.add_tyre(rear_right)
    car.add_tyre(front_left)
    car.add_tyre(front_right)

    with pytest.raises(ValueError, match = "Cannot add more than four tyres"):
        car.add_tyre(front_right2)


"""
add_tyre() cannot have duplicate positions
"""
def test_cannot_have_duplicate_positions():
    car = Car()
    rear_left = Tyre("rear left")
    car.add_tyre(rear_left)
    rear_left_duplicate = Tyre("rear left")

    with pytest.raises(Exception, match = "Tyre already exists. Cannot add any tyres in this position"):
        car.add_tyre(rear_left_duplicate)


"""
get latest() only displays position information if rest of the tyre data has not been added
"""
def test_display_positon_information_if_rest_of_tyre_data_is_empty():
    car = Car()
    rear_left = Tyre("rear left")
    rear_right = Tyre("rear right")
    car.add_tyre(rear_left)
    car.add_tyre(rear_right)
    assert car.get_latest() == {"rear left":[], "rear right":[]}
