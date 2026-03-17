from lib.listing import Listing

""""
Initially, the listing 
can be construct with an id, name, description, price per night, available from, available to, user_id
"""
def test_listing_constructs_with_all_attribute():
    listing = Listing(1, "35 Windsor Avenue", "Nice house next to beach", 110.25, "2026-03-16", "2026-03-26", 1)
    assert listing.id == 1
    assert listing.name == "35 Windsor Avenue"
    assert listing.description == "Nice house next to beach"
    assert listing.price_per_night == 110.25
    assert listing.available_from == "2026-03-16"
    assert listing.available_to == "2026-03-26"
    assert listing.user_id == 1


""""
Two listing with the same values are the same
"""
def test_two_listing_are_equal():
    listing1 = Listing(1, "35 Windsor Avenue", "Nice house next to beach", 110.25, "2026-03-16", "2026-03-26", 1)
    listing2 = Listing(1, "35 Windsor Avenue", "Nice house next to beach", 110.25, "2026-03-16", "2026-03-26", 1)

    assert listing1 == listing2

""""
The listing can be formatted nicely
"""
def test_listing_format_nicely():
    listing = Listing(1, "35 Windsor Avenue", "Nice house next to beach", 110.25, "2026-03-16", "2026-03-26", 1)

    assert str(listing) == "Listing(1, 35 Windsor Avenue, Nice house next to beach, 110.25, 2026-03-16, 2026-03-26, 1)"
