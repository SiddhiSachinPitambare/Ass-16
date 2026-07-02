class ShoppingCart:
    def __init__(self, product_name, quantity, price):
        self.product_name = product_name
        self.quantity = quantity
        self.price = price

    def total_cost(self):
        return self.quantity * self.price

    def display_bill(self):
        print("Product:", self.product_name)
        print("Quantity:", self.quantity)
        print("Price:", self.price)
        print("Total Cost:", self.total_cost())

product = input("Enter Product Name: ")
qty = int(input("Enter Quantity: "))
price = float(input("Enter Price: "))

cart = ShoppingCart(product, qty, price)
cart.display_bill()