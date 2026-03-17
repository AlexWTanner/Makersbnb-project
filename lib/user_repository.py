class UserRepository:
    def __init__(self, connection):
        self._connection = connection
    
    def create(self, first_name, last_name, email, password_hash):
        query = "INSERT INTO users (first_name, last_name, email, password) VALUES (%s, %s, %s, %s);"

        self._connection.execute(query, (first_name, last_name, email, password_hash))
    
    def find_by_email(self, email):
        query = "SELECT id, first_name, last_name, email, password FROM users WHERE email = %s;"

        result = self._connection.execute(query, (email,))
        
        if len(result) == 0:
            return None
        
        return result[0]