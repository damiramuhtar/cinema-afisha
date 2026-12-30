from models import Movie

assert Movie("A", "drama", 8.2).is_popular() is True
assert Movie("B", "comedy", 7.5).is_popular() is False
print("PASS: 2 tests")
