class Listing:
    def __init__(self, id, name, description, price_per_night, available_from, available_to, user_id):
        self.id = id
        self.name = name 
        self.description = description
        self.price_per_night = price_per_night 
        self.available_from = available_from 
        self.available_to = available_to 
        self.user_id = user_id

    def __eq__(self, other_value):
        return self.__dict__ == other_value.__dict__
    
    def __repr__(self):
        return f"Listing({self.id}, {self.name}, {self.description}, {self.price_per_night}, {self.available_from}, {self.available_to}, {self.user_id})"