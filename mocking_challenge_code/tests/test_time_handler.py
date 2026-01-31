from lib.time_zone import *
from lib.time_handler import *
from unittest.mock import Mock
import pytest

def test_properties():
    #tz1 = TimeZone("Paris", 1)
    mock_tz1 = Mock()
    #tz2 = TimeZone("Cluj-Napoca", 3)
    mock_tz2 = Mock()
    mock_requester = Mock(name="requester")
    th = TimeHandler([mock_tz1, mock_tz2], mock_requester)
    assert th.zone_list == [mock_tz1, mock_tz2]

def test_list_cities():
    #tz1 = TimeZone("Paris", 1)
    mock_tz1 = Mock()
    mock_tz1.city = "Paris"
    mock_tz1.gmt_diff = 1
    #tz2 = TimeZone("Cluj-Napoca", 3)
    mock_tz2 = Mock()
    mock_tz2.city = "Cluj-Napoca"
    mock_tz2.gmt_diff = 3
    mock_requester = Mock(name="requester")
    th = TimeHandler([mock_tz1, mock_tz2], mock_requester)
    assert th.print_cities() == "Paris, Cluj-Napoca"

def test_adding_zone():
    #tz1 = TimeZone("Paris", 1)
    mock_tz1 = Mock()
    mock_tz1.city = "Paris"
    mock_tz1.gmt_diff = 1
    #tz2 = TimeZone("Cluj-Napoca", 3)
    mock_tz2 = Mock()
    mock_tz2.city = "Cluj-Napoca"
    mock_tz2.gmt_diff = 3
    mock_requester = Mock(name="requester")
    th = TimeHandler([mock_tz1], mock_requester)
    assert th.zone_list == [mock_tz1]
    th.add_zone(mock_tz2)
    assert th.zone_list == [mock_tz1, mock_tz2]
    

#@pytest.mark.skip(reason="not easily runnable")
def test_get_current_gmt_time():
    mock_requester = Mock()
    mock_response = Mock()
    th = TimeHandler([], mock_requester)
    mock_requester.get.return_value = mock_response
    mock_response.json.return_value = {"datetime":"2025-10-16T15:33:43.510903+00:00"}
    assert th.get_current_gmt_time() == "15:33"

#@pytest.mark.skip(reason="not easily runnable")
def test_print_current_time_zone_times():
    #tz1 = TimeZone("Paris", 1)
    mock_tz1 = Mock()
    mock_tz1.city = "Paris"
    mock_tz1.gmt_diff = 1
    #tz2 = TimeZone("Cluj-Napoca", 3)
    mock_tz2 = Mock()
    mock_tz2.city = "Cluj-Napoca"
    mock_tz2.gmt_diff = 3

    mock_requester = Mock()
    mock_response = Mock()
    th = TimeHandler([mock_tz1, mock_tz2], mock_requester)
    mock_requester.get.return_value = mock_response
    mock_response.json.return_value = {"datetime":"2025-10-16T15:33:43.510903+00:00"}
    assert th.print_current_time_zone_times() == "Times are Paris at 16:33, Cluj-Napoca at 18:33"