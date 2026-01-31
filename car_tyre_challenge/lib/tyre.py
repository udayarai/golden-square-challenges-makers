from datetime import datetime, date
import re

class Tyre:
    # User-facing properties:
    #   position: string

    def __init__(self, position):
        # Parameters:
        #   position: string (for e.g. front left, front right, rear left, rear right)
        specified_positions = ["front left", "front right", "rear left", "rear right"]
        
        formatted_position = position.strip().lower() #ignores front and end spaces and case sensitive cases

        if formatted_position in specified_positions:
            self.position = formatted_position #   Sets the position properties
        else:
            raise Exception("Invalid position")     #if unspecified position rejects

        # Self instance variable tyre data stores tyre information
        self.tyre_data = [] #list of dictionaries e.g. [{"pressure" : ..., "tread depth" : ..., "date" : ...}]
        
        

    def add_tyre_data(self, pressure, tread_depth, date):
        #Parameters:
        #   pressure: float in bar (e.g. 2.2 bar)
        #   tread_depth: float in mm (e.g. 6 mm)
        #   date: DateTime object (2025-10-14)
        # Returns:
        #   Nothing
        #Side-effects:
        #   adds tyre data such as pressure, tread depth and when those were taken to self.tyre_data
        try:
            date_object = datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Invalid date expected YYYY-MM-DD")
        except TypeError:
            raise TypeError("Wrong date type")

        self.tyre_data.append({"pressure":float(pressure), "tread depth":float(tread_depth), "date":date_object})
        
