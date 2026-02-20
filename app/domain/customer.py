from __future__ import annotations

from .movie import Movie
from .rental import Rental


class Customer:

    FREQUENT_RENTER_POINTS_TO_ADD=1
    MIN_DAYS_FRENQUENT_RENTER_BONUS=1
    RENTAL_COST_REGULAR=2
    RENTAL_COST_CHILDREN=1.5
    MIN_DAYS_RENTAL_UPCHARGE_REGULAR=2
    MIN_DAYS_RENTAL_UPCHARGE_CHILDREN=3
    COEF_RENTAL_UPCHARGE=1.5
    COEF_RENTAL_COST_NEW_RELEASE=3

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
                    each.days_rented > self.MIN_DAYS_FRENQUENT_RENTER_BONUS:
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
                rental_cost += self.RENTAL_COST_REGULAR
                if rental.days_rented > self.MIN_DAYS_RENTAL_UPCHARGE_REGULAR:
                    rental_cost += (rental.days_rented - self.MIN_DAYS_RENTAL_UPCHARGE_REGULAR) * self.COEF_RENTAL_UPCHARGE

            case Movie.NEW_RELEASE:
                rental_cost += rental.days_rented * self.COEF_RENTAL_COST_NEW_RELEASE

            case Movie.CHILDRENS:
                rental_cost += self.RENTAL_COST_CHILDREN
                if rental.days_rented > self.MIN_DAYS_RENTAL_UPCHARGE_CHILDREN:
                    rental_cost += (rental.days_rented - self.MIN_DAYS_RENTAL_UPCHARGE_CHILDREN) * self.COEF_RENTAL_UPCHARGE

        return rental_cost
