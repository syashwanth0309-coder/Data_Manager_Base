import json
import os
from models import FoodProduct, MedicineProduct


# exceptions
class ProductError(Exception):
    pass


class ProductNotFoundError(ProductError):
    pass


class InvalidPriceError(ProductError):
    pass


class InvalidProductTypeError(ProductError):
    pass


class ProductManager():
    def __init__(self):
        self.products = []
        self.load_from_file()

    def find_by_code(self, code):
        for product in self.products:
            if product.prod_code == code:
                return product
        return ProductNotFoundError("Product not found")

    def load_from_file(self):
        if not os.path.exists("products.json"):
            return
        with open("products.json", "r") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = []
        self.products = [self.dict_to_product(item) for item in data]

    def save_to_file(self):
        with open("products.json", "w") as file:
            json.dump([self.product_to_dict(p)
                      for p in self.products], file, indent=1)

    def is_found(self, product):
        if not product:
            print("! PRODUCT NOT FOUND !")

    def add_product(self):  # add
        PRODUCT_TYPES = {"medicine": MedicineProduct, "food": FoodProduct}

        try:
            ptype = input("Product Type (Medicine/Food): ").lower()
            if ptype not in PRODUCT_TYPES:
                raise InvalidProductTypeError("Invalid product type")

            code = input("Product Code            : ").strip()
            name = input("Product Name            : ").strip()

            price_input = input("Product Price           : ")
            price = float(price_input)
            if price <= 0:
                raise InvalidPriceError("Price must be greater than zero")

            expiry = input("Product Expiry (MM/YYYY): ").strip()

            product = PRODUCT_TYPES[ptype](code, name, price, expiry)
            self.products.append(product)
            self.save_to_file()

            print(f"{ptype.title()} Product added successfully")

        except ValueError:
            print("Price must be a number")

        except ProductError as e:
            print(e)

    def view_by_types(self, product_class):  # view
        found = False
        print(f"\n{product_class.__name__.replace('Product', '')} List")
        print("------------------------------")
        for product in self.products:
            if isinstance(product, product_class):
                print(product.display())
                print("------------------------------")
                found = True
        if not found:
            print("! NO PRODUCTS FOUND !")

    def view_products(self):  # view all
        if not self.products:
            print("! NO PRODUCTS AVAILABLE !")
            return
        print("\nProduct List: \n------------------------------")
        for product in self.products:
            print(f"{product.display()}\n------------------------------")

    def update_product(self):  # update
        try:
            code = input("Enter Product Code: ")
            product = self.find_by_code(code)

            print(product.display())

            new_name = input("New Name (Enter to skip): ")
            new_price = input("New Price (Enter to skip): ")
            new_expiry = input("New Expiry (Enter to skip): ")

            if new_name:
                product.prod_name = new_name

            if new_price:
                price = float(new_price)
                if price <= 0:
                    raise InvalidPriceError("Price must be > 0")
                product.prod_price = price

            if new_expiry:
                product.prod_expiry = new_expiry

            self.save_to_file()
            print("Product updated successfully")

        except ProductError as e:
            print(e)

        except ValueError:
            print("Invalid price input")

    def search_product(self):  # search
        try:
            code = input("Enter Product Code: ")
            product = self.find_by_code(code)
            print(product.display())

        except ProductNotFoundError as e:
            print(e)

    def delete_product(self):
        try:
            code = input("Enter Product Code: ")
            product = self.find_by_code(code)

            print(product.display())
            confirm = input("Are you sure? (y/n): ").lower()

            if confirm == "y":
                self.products.remove(product)
                self.save_to_file()
                print("Product deleted")

        except ProductNotFoundError as e:
            print(e)

    def product_to_dict(self, product):
        return {
            "type": product.__class__.__name__,
            "code": product.prod_code,
            "name": product.prod_name,
            "price": product.prod_price,
            "expiry": product.prod_expiry
        }

    def dict_to_product(self, data):
        if data["type"] == "MedicineProduct":
            return MedicineProduct(
                data["code"], data["name"], data["price"], data["expiry"]
            )
        elif data["type"] == "FoodProduct":
            return FoodProduct(
                data["code"], data["name"], data["price"], data["expiry"]
            )
