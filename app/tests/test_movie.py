from app.domain.movie import Movie

def test_should_get_correct_price_code_given_correct_price_code():
    #Arrange
    expected_price=10
    actualmovie=Movie("pytet",expected_price)

    #Act + Assert
    assert actualmovie.price_code==expected_price