from lib.tyre import *
import pytest
from datetime import datetime, date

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
    with pytest.raises(Exception, match="Invalid position"):
        rear_left = Tyre("rear lefts")


"""
given tyre pressure, tread_depth and date add_tyre_data() adds information to self.tyre_data
"""
def test_given_pressure_tread_depth_date_add_info_to_tyre_data():
    rear_left = Tyre("rear left")
    rear_left.add_tyre_data(2.5, 5.5, "2025-10-25")
    assert rear_left.tyre_data == [{"pressure": 2.5, "tread depth": 5.5, "date":datetime(2025,10,25).date()}]
