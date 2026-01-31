from lib.car import *
from lib.tyre import *

"""
given a tyre
add_tyre() adds tyre to self.car_tyre_list
"""
def test_given_a_tyre_adds_tyre_to_car_tyre_list():
    car = Car()
    rear_left = Tyre("rear left")
    car.add_tyre(rear_left)
    assert car.car_tyre_list == [rear_left]


"""
given multiple tyres
add_tyre() adds tyres to self.car_tyre_list
"""
def test_given_multiple_tyres_adds_to_car_tyre_list():
    car = Car()
    rear_left = Tyre("rear left")
    rear_right = Tyre("rear right")
    car.add_tyre(rear_left)
    car.add_tyre(rear_right)
    assert car.car_tyre_list == [rear_left, rear_right]


"""
when multiple tyres have been added to car
get_latest() displays the latest information about position, pressure, tread depth, date
"""
def test_when_given_multiple_tyres_get_latest_displays_latest_information():
    car = Car()
    rear_left = Tyre("rear left")
    rear_left.add_tyre_data("2.5", "6", "2025-10-12")
    rear_left.add_tyre_data("2.4", "5.9", "2025-10-13")
    rear_right = Tyre("rear right")
    rear_right.add_tyre_data("2.5", "5.5", "2025-10-12")
    rear_right.add_tyre_data("2.4", "5.5", "2025-10-13")
    car.add_tyre(rear_left)
    car.add_tyre(rear_right)
    assert car.get_latest() == {"rear left" : {"pressure": 2.4, "tread depth" : 5.9, "date": datetime(2025,10,13).date()}, "rear right" : {"pressure": 2.4, "tread depth" : 5.5, "date": datetime(2025,10,13).date()}}