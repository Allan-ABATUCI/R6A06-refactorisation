from app.domain.customer import Customer
from app.domain.customer import Rental
from app.domain.customer import Movie
customer=Customer(name="pytest")
rental=Rental(Movie("pytest",price_code=10),days_rented=5)
print(customer.statement())
 