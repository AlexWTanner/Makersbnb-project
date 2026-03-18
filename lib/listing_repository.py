from lib.listing import Listing

class ListingRepository:
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute("SELECT * FROM listings")
        listings = []
        for row in rows:
            item = Listing(row["id"], row["name"], row["description"], float(row["price_per_night"]), str(row["available_from"]), str(row["available_to"]), row['user_id'])
            listings.append(item)
        return listings
    
    def find(self, listing_id):
        rows = self._connection.execute('SELECT * FROM listings WHERE id = %s', [listing_id])
        row = rows[0]
        return Listing(row["id"], row["name"], row["description"], float(row["price_per_night"]), str(row["available_from"]), str(row["available_to"]), row['user_id'])
    
    def create(self, listing):
        rows = self._connection.execute(
            "INSERT INTO listings (name, description, price_per_night, available_from, available_to, user_id) VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
            [listing.name, listing.description, listing.price_per_night, listing.available_from, listing.available_to, listing.user_id]
        )
        listing.id = rows[0]['id']
        return None