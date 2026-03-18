from lib.listing import Listing
from lib.listing_repository import ListingRepository

"""
When I call #all
I get all the listings in the listings table
"""

def test_all(db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    repository = ListingRepository(db_connection)
    assert repository.all() == [
        Listing(1, '35 Windsor Avenue', 'Nice house next to beach', 110.25, '2026-03-16', '2026-03-26', 1),
        Listing(2, '45 Buckingham Palace', 'Large house in the city', 120.00, '2026-03-16', '2026-03-26', 2),
        Listing(3, '21 Carnaby Way', 'Small windowless house', 12.25, '2026-04-01', '2026-05-02', 3)
    ]


# """
# When I call #find with an id
# I get that listing back
# """
def test_find(db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    repository = ListingRepository(db_connection)
    assert repository.find(1) == Listing(1, '35 Windsor Avenue', 'Nice house next to beach', 110.25, '2026-03-16', '2026-03-26', 1)

"""
When I call #create
I create a listing in the database
And I can see it back in #all
"""
def test_create(db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    repository = ListingRepository(db_connection)
    listing = Listing(None, '5 Bellamy Drive', 'Modern studio apartment near the city', 35.00, '2026-03-25', '2026-05-29', 1)
    repository.create(listing)
    assert listing.id == 4
    assert repository.all() == [
        Listing(1, '35 Windsor Avenue', 'Nice house next to beach', 110.25, '2026-03-16', '2026-03-26', 1),
        Listing(2, '45 Buckingham Palace', 'Large house in the city', 120.00, '2026-03-16', '2026-03-26', 2),
        Listing(3, '21 Carnaby Way', 'Small windowless house', 12.25, '2026-04-01', '2026-05-02', 3),
        Listing(4, '5 Bellamy Drive', 'Modern studio apartment near the city', 35.00, '2026-03-25', '2026-05-29', 1)
    ]


