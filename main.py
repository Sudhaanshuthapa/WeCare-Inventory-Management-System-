import datetime
import read
import operations
import write
read.read_products(filename="products.txt")
products = read.products



print("-------            WeCare Beauty Products            -------")# display wholesale name
print("-------            New Baneshwor,Kathmandu           -------")
print("")
print("1. Display:"+"")#display
print("2. Sale Process:"+"")# Sales_product
print("3. Restock:"+"")# restock
print("4. Exit: "+"")# for exit
print("")
while True:
    ab = input("Enter your choice ")
    if ab == '1':
        print("Continue shopping")
        selected_product=operations.choose_product(products)
        read.display_products(products, selected_product)
    elif ab == '2':
        customer_name, Bought, Sale_amount = operations.Sales_product(products)
        write.sale_invoice(customer_name, Bought, Sale_amount, products)
        
    elif ab == '3':
         Sup,Torestock,Overall_Expenses,vat_amt,total=operations.Restock_product(products)
         write.restock_invoice(Sup,Torestock,Overall_Expenses,vat_amt,total,products)
    elif ab == '4':
        print("Exit:")
        exit()
    else:
        print("Invalid!!!")









