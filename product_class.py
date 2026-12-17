class Product:
    """ Class Product defines products available in the system,Attributes: product_id, product_name, price, stock,
    Methods: update_price, update_stock,calculate_stock_value"""

    def __init__(self, product_id, product_name, price, stock):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.stock = stock

    def update_price(self, price):
        self.price = price

    def update_stock(self, stock):
        self.stock = stock

    def calculate_stock_value(self):
        return self.price * self.stock

    def __str__(self):
        return f"Product: {self.product_name}, Price: €{self.price}"