
from app.domain.customer import Customer
from app.domain.rental import Rental
from app.domain.movie import Movie

def test_should_get_correct_rentals_when_add_rental_given_correct_rental():
    #Arrange
    customer=Customer("pytest")
    days_rented=5
    rental=Rental(Movie("pytest",price_code=0),days_rented)
    expected_rentals=[rental]
    #Act
    customer.add_rental(rental)
    actual_rentals=customer._rentals
    #Assert
    assert actual_rentals==expected_rentals

def test_get_correct_statement_given_gt_2_days_regular_rental():
    #Arrange
    customer=Customer(name="pytest")
    rental=Rental(Movie("pytest",price_code=0),days_rented=5)
    expected="Record for " + customer.name + "\n"+"\t" + rental.movie.title + "\t" + str(2+(rental.days_rented - 2) * 1.5) + "\nAmount owed is " + str(2+(rental.days_rented - 2) * 1.5) +"\n"+ "You earned " + str(1) + \
                " frequent renter points"
    
    #Act
    customer.add_rental(rental)
    acutal=customer.statement()
    #Assert
    assert acutal==expected
def test_get_correct_statement_given_lt_2_days_regular_rental():
    #Arrange
    customer=Customer(name="pytest")
    rental=Rental(Movie("pytest",price_code=0),days_rented=1)
    expected="Record for " + customer.name + "\n"+"\t" + rental.movie.title + "\t" + str(2.0) + "\nAmount owed is " + str(2.0) +"\n"+ "You earned " + str(1) + \
                " frequent renter points"
    
    #Act
    customer.add_rental(rental)
    acutal=customer.statement()
    #Assert
    assert acutal==expected

def test_get_correct_statement_given_lt_1_days_new_release_rental():
    #Arrange
    customer=Customer(name="pytest")
    rental=Rental(Movie("pytest",price_code=1),days_rented=0)
    expected="Record for " + customer.name + "\n"+"\t" + rental.movie.title + "\t" + str(float(rental.days_rented * 3)) + "\nAmount owed is " + str(float(rental.days_rented * 3)) +"\n"+ "You earned " + str(1) + \
                " frequent renter points"
    
    #Act
    customer.add_rental(rental)
    acutal=customer.statement()
    #Assert
    assert acutal==expected

def test_get_correct_statement_given_gt_1_days_new_release_rental():
    #Arrange
    customer=Customer(name="pytest")
    rental=Rental(Movie("pytest",price_code=1),days_rented=2)
    expected="Record for " + customer.name + "\n"+"\t" + rental.movie.title + "\t" + str(float(rental.days_rented * 3)) + "\nAmount owed is " + str(float(rental.days_rented * 3)) +"\n"+ "You earned " + str(2) + \
                " frequent renter points"
    
    #Act
    customer.add_rental(rental)
    acutal=customer.statement()
    #Assert
    assert acutal==expected

def test_get_correct_statement_given_lt_3_days_children_rental():
    #Arrange
    customer=Customer(name="pytest")
    rental=Rental(Movie("pytest",price_code=2),days_rented=0)
    expected="Record for " + customer.name + "\n"+"\t" + rental.movie.title + "\t" + str(1.5) + "\nAmount owed is " + str(1.5) +"\n"+ "You earned " + str(1) + \
                " frequent renter points"
    
    #Act
    customer.add_rental(rental)
    acutal=customer.statement()
    #Assert
    assert acutal==expected

def test_get_correct_statement_given_gt_3_days_children_rental():
    #Arrange
    customer=Customer(name="pytest")
    rental=Rental(Movie("pytest",price_code=2),days_rented=4)
    expected="Record for " + customer.name + "\n"+"\t" + rental.movie.title + "\t" + str(1.5+(rental.days_rented - 3) * 1.5) + "\nAmount owed is " + str(1.5+(rental.days_rented - 3) * 1.5) +"\n"+ "You earned " + str(1) + \
                " frequent renter points"
    
    #Act
    customer.add_rental(rental)
    acutal=customer.statement()
    #Assert
    assert acutal==expected