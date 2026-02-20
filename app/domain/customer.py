from __future__ import annotations

from .movie import Movie
from .rental import Rental


class Customer:

    FREQUENT_RENTER_POINTS_TO_ADD=1
    MAX_DAYS_FRENQUENT_RENTER_BONUS=1
    def __init__(self, name: str):
        self._name = name
        self._rentals: list[Rental] = []



    @property
    def name(self) -> str:
        return self._name

    @property
    def rentals(self) -> list[Rental]:
        return self._rentals

    @name.setter
    def name(self, name: str):
        self._name = name

    @rentals.setter
    def rentals(self, rentals: list[Rental]):
        self._rentals = rentals


    def add_rental(self, arg: Rental):
        self._rentals.append(arg)

    def statement(self) -> str:
        total_amount = 0.0
        frequent_renter_points = 0

        rentals = iter(self._rentals)

        result = "Record for " + self._name + "\n"
        while True:
            try:
                rental_cost = 0.0
                each = next(rentals)
            except StopIteration:
                break

            #determine amounts for each line
            rental_cost+=self.amount_for_current_rental(each)

            # add frequent renter points
            frequent_renter_points += self.FREQUENT_RENTER_POINTS_TO_ADD

            # add bonus for a two day new release rental
            if (each.movie.price_code == Movie.NEW_RELEASE) and \
                    each.days_rented > self.MAX_DAYS_FRENQUENT_RENTER_BONUS:
                frequent_renter_points += self.FREQUENT_RENTER_POINTS_TO_ADD
            
            #show figures for this rental
            result += "\t" + each.movie.title + "\t" + str(rental_cost) + "\n"
            total_amount += rental_cost

        #add footer lines
        result += "Amount owed is " + str(total_amount) + "\n"
        result += "You earned " + str(frequent_renter_points) + \
                " frequent renter points"
        return result
    
    def amount_for_current_rental(self,rental):
        """determine amounts for each line"""

        rental_cost=0
        match rental.movie.price_code:

            case Movie.REGULAR:
                rental_cost += 2
                if rental.days_rented > 2:
                    rental_cost += (rental.days_rented - 2) * 1.5

            case Movie.NEW_RELEASE:
                rental_cost += rental.days_rented * 3

            case Movie.CHILDRENS:
                rental_cost += 1.5
                if rental.days_rented > 3:
                    rental_cost += (rental.days_rented - 3) * 1.5

        return rental_cost
