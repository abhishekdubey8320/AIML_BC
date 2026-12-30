class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_products(self,product_name,price):
        self.cart[product_name] = price

    def remove_product(self,remove_product):
        del self.cart[remove_product]

    def calculate_total(self):
        total = 0
        for value in self.cart.values():
            total += value
        return  total
        
    def calculate_discount(self):
        total = self.calculate_total()
        if total > 5000:
            discount = (total * 10) / 100
            return discount
        else : 
            return 0


    def display(self):
        print("Shopping Cart")
        print("-" * 30)
        for key,value in self.cart.items():
            print(key," " * 10,value)
        print("-" * 30)
        print("Total : ",self.calculate_total())
        print("Discount : ",self.calculate_discount())
        print("Final Amount : ", self.calculate_total() - self.calculate_discount())

        


c = ShoppingCart()
c.add_products("Tablet", 20000)
c.add_products("Laptop",40000)
c.add_products("Mobile",30000)
c.add_products("Tv", 20000)

c.remove_product("Mobile")
c.display()