from __future__ import annotations

from app.domain.movie import Movie


class Rental:
    
   
    RENTAL_COST_REGULAR=2
    RENTAL_COST_CHILDREN=1.5
    MIN_DAYS_RENTAL_UPCHARGE_REGULAR=2
    MIN_DAYS_RENTAL_UPCHARGE_CHILDREN=3
    COEF_RENTAL_UPCHARGE=1.5
    COEF_RENTAL_COST_NEW_RELEASE=3

    def __init__(self, movie: Movie, days_rented: int):
        self._movie = movie
        self._days_rented = days_rented

    @property
    def days_rented(self):
        return self._days_rented

    @property
    def movie(self):
        return self._movie

    @movie.setter
    def movie(self, movie: Movie):
        self._movie = movie

    @days_rented.setter
    def days_rented(self, value):
        self._days_rented = value
    
    def get_charge(self):
        rental_cost=0
        match self.movie.price_code:

            case Movie.REGULAR:
                rental_cost += self.RENTAL_COST_REGULAR
                if self.days_rented > self.MIN_DAYS_RENTAL_UPCHARGE_REGULAR:
                    rental_cost += (self.days_rented - self.MIN_DAYS_RENTAL_UPCHARGE_REGULAR) * self.COEF_RENTAL_UPCHARGE

            case Movie.NEW_RELEASE:
                rental_cost += self.days_rented * self.COEF_RENTAL_COST_NEW_RELEASE

            case Movie.CHILDRENS:
                rental_cost += self.RENTAL_COST_CHILDREN
                if self.days_rented > self.MIN_DAYS_RENTAL_UPCHARGE_CHILDREN:
                    rental_cost += (self.days_rented - self.MIN_DAYS_RENTAL_UPCHARGE_CHILDREN) * self.COEF_RENTAL_UPCHARGE
        return rental_cost