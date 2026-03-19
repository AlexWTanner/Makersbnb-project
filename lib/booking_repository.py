class BookingRepository:
    def __init__(self, connection):
        self._connection = connection
    
    def create(self, user_id, listing_id, booking_date, status):
        query = "INSERT INTO bookings (user_id, listing_id, booking_date, status) VALUES (%s, %s, %s, %s)"

        self._connection.execute(query, (user_id, listing_id, booking_date, status))

    def find_confirmed_booking(self, listing_id, booking_date):
        query = "SELECT * FROM bookings WHERE listing_id = %s AND booking_date = %s AND status = 'confirmed'"

        result = self._connection.execute(query, (listing_id, booking_date))
        return result
    
    def find_pending_for_host(self, user_id):
        query = "SELECT b.id, b.booking_date, l.name FROM bookings b JOIN listings l ON b.listing_id = l.id  WHERE l.user_id = %s AND b.status = 'pending'"
        results = self._connection.execute(query, (user_id,))
        return [{"id": r["id"], "booking_date": r["booking_date"], "name": r["name"]} for r in results]
    
    def update_status(self, booking_id, status):
        query = "UPDATE bookings SET status = %s WHERE id = %s"

        self._connection.execute(query, (status, booking_id))
