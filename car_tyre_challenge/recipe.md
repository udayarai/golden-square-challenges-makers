# Car Multi-Class Planned Design Recipe
Car is the main class and Tyres is the helper class

## 1. Describe the Problem

```
As a car owner
So that I can keep a record of details about my tyres
I want to keep track of the tyres individually, by their position on my car

As a car owner
So that I have the two important pieces of data for a tyre
I want to be able to record both tyre pressure and tyre tread depth

As a car owner
So that I have a history of tyre readings
I want to be able to keep a record of historical readings, when those were, as well as current readings

As a car owner
So that I can see the details of my car at a glance
I want to list the tyres' positions, latest readings and when those were
```

## 2. Design the Class System

_Consider diagramming out the classes and their relationships. Take care to
focus on the details you see as important, not everything. The diagram below
uses asciiflow.com but you could also use excalidraw.com, draw.io, or miro.com_

```
refer to drawing.excalidraw
```

_Also design the interface of each class in more detail._

```python
class Car:
    # User-facing properties:
    #   tracks: list of instances of Track

    def __init__(self):
        #Parameters
        #   None
        #self instance variable
        #   self.car_tyre_list = [] #Empty list
        #   self.all_tyre_data = {} #Empty dictionary that can store 
        #   for e.g. {"front left" : [{"pressure" : ..., "tread depth" : ..., "date" : ..."}, {"pressure" : ..., "tread depth" : ..., "date" : ..."}]}
        pass # No code here yet

    def add_tyre(self, tyre):
        # Parameters:
        #   tyre: an instance of Tyres class
        # Side-effects:
        #   Adds the tyre to self.car_tyre_list
        pass # No code here yet

    def get_latest(self):
        # Parameters:
        #   None
        # Returns:
        #   A list of the "positions, latest readings and when those were recorded"
        #   for e.g. {"front left" : {"pressure" : ..., "tread depth" : ..., "date" : ..."} and so on}
        pass # No code here yet


class Tyre:
    # User-facing properties:
    #   position: string

    def __init__(self, position):
        # Parameters:
        #   position: string (for e.g. front left, front right, rear left, rear right)
        # Self instance variable
        #   self.tyre_data = [] #list of dictionaries e.g. [{"pressure" : ..., "tread depth" : ..., "date" : ...}]
        #   Sets the position properties
        pass # No code here yet

    def add_tyre_data(self, pressure, tread_depth, date):
        #Parameters:
        #   pressure: float in bar (e.g. 2.2 bar)
        #   tread_depth: float in mm (e.g. 6 mm)
        #   date: DateTime object (2025-10-14)
        # Returns:
        #   Nothing
        #Side-effects:
        #   adds tyre data such as pressure, tread depth and when those were taken to self.tyre_data
        pass # No code here yet
        

```

## 3. Create Examples as Integration Tests

_Create examples of the classes being used together in different situations and
combinations that reflect the ways in which the system will be used._

```python
 Integration tests

"""
given a tyre
add_tyre() adds tyre to self.car_tyre_list
"""
car = Car()
rear_left = Tyre("rear left")
car.add_tyre(rear_left)
car.car_tyre_list #=> [rear_left]


"""
when multiple tyres have been added to car
get_latest() displays the latest information about position, pressure, tread depth, date
"""
car = Car()
rear_left = Tyre("rear left")
rear_left.add_tyre_data("2.5", "6", "12-10-2025")
rear_left.add_tyre_data("2.4", "5.9", "2025-10-13")
rear_right = Tyre("rear right")
rear_right.add_tyre_data("2.5", "5.5", "2025-10-12")
rear_right.add_tyre_data("2.4", "5.5", "2025-10-13")
car.add_tyre(rear_left)
car.add_tyre(rear_right)
car.get_latest() #=> [{"position": "rear left", "pressure": 2.4, "tread depth" : 5.9, "date": 2025-10-13}, {"position": "rear right",  "pressure": 2.4, "tread depth" : 5.9, "date": 2025-10-13}]

"""
given multiple tyres
get_latest() displays latest information from self.car_tyre_list
"""
car = Car()
rear_left = Tyre("rear left")
rear_right = Tyre("rear right")
car.add_tyre(rear_left)
car.add_tyre(rear_right)
car.car_tyre_list #=> [rear_left, rear_right]

```

## 4. Create Examples as Unit Tests

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python
# Car class Unit tests
""" 
check tyre is an instance of tyres class
"""
car = Car()
car.add_tyre("rear_left") #=> raise exception with message "argument is not an instance of Tyre class"


"""
add_tyre() only adds 4 tyres if tyres more than 4 then error message "cannot add more than four tyres"
"""
car = Car()
rear_left = Tyre("rear left")
rear_right = Tyre("rear right")
front_right = Tyre("front right")
front_left = Tyre("front left")
front_right2 = Tyre("front right")

car.add_tyre(rear_left) #=> "Cannot add more than four tyres"


"""
add_tyre() cannot have duplicate positions
"""
car = Car()
rear_left = Tyre("rear left")
car.add_tyre(rear_left)
rear_left_duplicate = Tyre("rear left")
car.add_tyre(rear_left_duplicate) #=> "Tyre already exists. Cannot add any tyres in this position"


"""
get latest() only displays position information if rest of the tyre data has not been added
"""
car = Car()
rear_left = Tyre("rear left")
rear_right = Tyre("rear right")
car.add_tyre(rear_left)
car.add_tyre(rear_right)
car.get_latest() #=> [{position: "rear left"}, {position: "rear right"}]

####################################################################################
#Tyre class unit tests
"""
Tyre() accepts position rear left, rear right, front left, front right
"""
rear_left = Tyre("rear left")
rear_right = Tyre("rear right")
front_left = Tyre("front left")
front_right = Tyre("front right")

rear_left.position => "rear left"
rear_right.position => "rear right"
front_left.position => "front left"
front_right.position => "front right"


"""
Tyre() rejects position other than rear left, rear right, front left, front right
and raises exception message "Invalid position"
"""
rear_left = Tyre("rear lefts") #=> "Invalid position"


"""
given tyre pressure, tread_depth and date add_tyre_data() adds information to self.tyre_data
"""
rear_left = Tyre("rear left")
rear_left.add_tyre_data(2.5, 6, "2025-10-25")
rear_left.tyre_data => [{"position":"rear left", "pressure": 2.5, "tread_depth": 5.5, "date":2025-10-2025}]#

```

_Encode each example as a test. You can add to the above list as you go._

## 5. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green,
refactor to implement the behaviour._
``` python
 
#Integration tests
from lib.car import *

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
    rear_left.add_tyre_data("2.5", "6", "12-10-2025")
    rear_left.add_tyre_data("2.4", "5.9", "2025-10-13")
    rear_right = Tyre("rear right")
    rear_right.add_tyre_data("2.5", "5.5", "2025-10-12")
    rear_right.add_tyre_data("2.4", "5.5", "2025-10-13")
    car.add_tyre(rear_left)
    car.add_tyre(rear_right)
    assert car.get_latest() == [{"position": "rear left", "pressure": 2.4, "tread depth" : 5.9, "date": 2025-10-13}, {"position": "rear right",  "pressure": 2.4, "tread depth" : 5.9, "date": 2025-10-13}]



```

# Unit test implementation

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python
# Car class Unit tests
from lib.car import *
from lib.tyre import *
import pytest

""" 
check tyre is an instance of tyres class
"""
def test_argument_tyre_is_instance_of_tyres_class():
    car = Car()
    with pytest.raises(TypeError, match = "argument is not an instance of Tyre class")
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

    with pytest.raises(Exception, match = "Cannot add more than four tyres")
        car.add_tyre(rear_left)


"""
add_tyre() cannot have duplicate positions
"""
def test_cannot_have_duplicate_positions():
    car = Car()
    rear_left = Tyre("rear left")
    car.add_tyre(rear_left)
    rear_left_duplicate = Tyre("rear left")

    with pytest.raises(Exception, match = "Tyre already exists. Cannot add any tyres in this position")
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
    assert car.get_latest() == [{position: "rear left"}, {position: "rear right"}]

####################################################################################
#Tyre class unit tests
from lib.tyre import *
import pytest

"""
Tyre() accepts position rear left, rear right, front left, front right
"""
def test_accepts_specified_positions():
    rear_left = Tyre("rear left")
    rear_right = Tyre("rear right")
    front_left = Tyre("front left")
    front_right = Tyre("front right")

    assert rear_left.position == "rear left"
    assert rear_right.position == "rear right"
    assert front_left.position == "front left"
    assert front_right.position == "front right"


"""
Tyre() rejects position other than rear left, rear right, front left, front right
and raises exception message "Invalid position"
"""
def test_rejects_position_other_than_specied_position():
    with pytest.raises(Exception, match="Invalid position")
        rear_left = Tyre("rear lefts")


"""
given tyre pressure, tread_depth and date add_tyre_data() adds information to self.tyre_data
"""
def test_given_pressure_tread_depth_date_add_info_to_tyre_data():
    rear_left = Tyre("rear left")
    rear_left.add_tyre_data(2.5, 6, "2025-10-25")
    assert rear_left.tyre_data == [{"position":"rear left", "pressure": 2.5, "tread_depth": 5.5, "date":2025-10-2025}]
```