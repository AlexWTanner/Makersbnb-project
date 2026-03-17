class UserRepository:
    def __init__(self, connection):
        self._connection = connection
    
    def create(self, first_name, last_name, email, password_hash):
        query = "INSERT INTO users (first_name, last_name, email, password) VALUES (%s, %s, %s, %s);"

        self._connection.execute(query, (first_name, last_name, email, password_hash))