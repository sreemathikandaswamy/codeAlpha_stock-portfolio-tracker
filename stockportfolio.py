print("Welcome to the Stock Portfolio Manager of grocery store")
stock={'oil':180, 'sugar':47, 'salt':22, 'rice':45, 'dal':120, 'soap':35, 'detergent':120, 'shampoo':120, 'toothpaste':90, 'biscuits':20, 'chocolate':50}
product_name=input("Enter the product name: ")
quantity=int(input("Enter the quantity: "))
if product_name in stock:
        print("Total price of",product_name,":",stock[product_name]*quantity)
else:
      print("Product not found in the stock.")
total_investment=sum(stock.values())
print("Total investment in the stock:",total_investment)
with open("stock.txt", "w") as file:
    file.write("Total investment in the stock: ")
    file.write(str(total_investment))