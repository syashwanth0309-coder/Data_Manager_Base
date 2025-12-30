from abc import ABC, abstractmethod


class Product(ABC):
    def __init__(self, code, name, price):
        self.prod_code = code
        self.prod_name = name
        self.prod_price = price

    def get_type(self):
        return self.__class__.__name__

    @abstractmethod
    def display(self):
        pass


class MedicineProduct(Product):
    def __init__(self, code, name, price, expiry):
        super().__init__(code, name, price)
        self.prod_expiry = expiry

    def display(self):
        return f"Product Details: \n------------------------------\nProduct Type: {self.get_type()}\nProduct code: {self.prod_code}\nName        : {self.prod_name}\nPrice       : {self.prod_price}\nExpiry      : {self.prod_expiry}\n------------------------------"


class FoodProduct(Product):
    def __init__(self, code, name, price, expiry):
        super().__init__(code, name, price)
        self.prod_expiry = expiry

    def display(self):
        return f"Product Details: \n------------------------------\nProduct Type: {self.get_type()}\nProduct code: {self.prod_code}\nName        : {self.prod_name}\nPrice       : {self.prod_price}\nExpiry      : {self.prod_expiry}\n------------------------------"