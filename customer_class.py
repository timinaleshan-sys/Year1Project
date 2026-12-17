class Customer:
    """ Class Customer defines a customer in the system,Attributes: customer_id, name, email, 
    phone, Methods update_details, change_email, change_phone """

    def __init__(self, customer_id, name, email, phone):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone

    def update_details(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    def change_email(self, email):
        self.email = email

    def change_phone(self, phone):
        self.phone = phone

    def __str__ (self):
        return f"Customer: {self.name}, Email: {self.email}"