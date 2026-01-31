from lib.tyre import *

class Car:
    # User-facing properties:
    #   tracks: list of instances of Track

    def __init__(self):
        #Parameters
        #   None
        #self instance variable
        self.car_tyre_list = [] #Empty list
        self.all_tyre_data = {}

        

    def add_tyre(self, tyre):
        # Parameters:
        #   tyre: an instance of Tyres class
        # Side-effects:
        #   Adds the tyre to self.car_tyre_list
        if not isinstance(tyre, Tyre):
            raise TypeError("argument is not an instance of Tyre class")
        
        if len(self.car_tyre_list) <= 3:    #when it checks its 3 it will add and value will become 4
            if len(self.car_tyre_list) > 0: #i.e. not empty
                for item in self.car_tyre_list:
                    if item.position == tyre.position: #if position matches
                        raise Exception("Tyre already exists. Cannot add any tyres in this position")
            
            self.car_tyre_list.append(tyre)
        else:
            raise ValueError("Cannot add more than four tyres")


    def get_latest(self):
        # Parameters:
        #   None
        # Returns:
        #   A list of the "positions, latest readings and when those were recorded"
        for tyre in self.car_tyre_list:
            if len(tyre.tyre_data) > 0: #if tyre data is not empty
                self.all_tyre_data[tyre.position] = tyre.tyre_data[-1]   #get the last list from tyre data
            else:
                self.all_tyre_data[tyre.position] = tyre.tyre_data  #return empty list
        return self.all_tyre_data

