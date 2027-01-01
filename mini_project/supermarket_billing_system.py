# Supermarket Billing System
# - Accept multiple product prices.
# - Calculate the total.
# - Apply discounts based on purchase amount.
# - Calculate GST.
# - Print the final bill.

class Supermarket_bill:
    def __init__(self):
        self.product_list = []
        self.discount = 0

    def product_price(self):
        while True:
            enter_price = float(input("Enter product price : "))
            if enter_price > 0:
                self.product_list.append(enter_price)
                
            else :
                break
    def total_amount(self):
        total = sum(self.product_list)
        return total
        
    def calculate_discount(self):
        total = self.total_amount()
        if total < 1000 :
            self.discount = 0
            return self.discount
        elif total > 1000 and total < 4999:
            self.discount = (total * 5) / 100
            return self.discount
        else :
            self.discount = (total * 10) / 100
            return self.discount
    def apply_dicount(self):
        total = self.total_amount()
        if total < 1000:
            #self.discount += 0
            return total
        elif total > 1000 and total < 4999:
            discount  = (total * 5) / 100
            #self.discount += discount
            total -= discount
            return total
        else:
            discount = (total * 10) / 100
            #self.discount += discount
            total -= discount
            return total
        

    def calculate_gst(self):
        bill = self.apply_dicount()
        gst = (bill * 18) / 100
        return gst

    def final_bill(self):
        bill = self.apply_dicount()
        gst = self.calculate_gst()
        final_Bill = bill + gst
        return final_Bill
    
    def bill(self):
        print("=" * 10," SUPERMARKET BILL ","=" * 10)
        print("Product Prices:")
        for x in self.product_list:
            print(x)
        print("Total Amount : ",self.total_amount())
        print("Discount : ",self.calculate_discount())
        print("Taxable Amount : ",self.apply_dicount())
        print("GST (18%) : ",self.calculate_gst())
        print("-" * 35)
        print("Final Amount : ","₹",self.final_bill())
        print("=" * 35)




s = Supermarket_bill()
s.product_price()
s.bill()