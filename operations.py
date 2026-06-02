import datetime




def choose_product(products):# function for choice
    """Takes number of product from user as input and checks if condition if condition is
    fulfilled
    parameters products
    returns selected_products"""

    try:
        choice = int(input("Enter the number of products:"+"")) - 1 # user input for choice
    except ValueError:
        print("Invalid input add integer")
        
    selected_product = 0
    if 0 <= choice < len(products): 
        selected_product = products[choice]
        return selected_product# functions returns the choice
    else:
        print("Invalid choice")
        exit()

def find_product(products, product_name):# to search products
    """To find and match the name of products
        parameters:
        products where each dictonary contains name, brand, stock, cost_price and country
    """
    for product in products:
        if product['name'].lower() == product_name.lower():
            return product# find products
    return None

def calculate_free(qty):# calculate free items
    """When an item is bought qty is divided by 3

    parameters: qty for buying product
    
    return:  qty // 3
    
    
    """
    return qty // 3 #Buy three free items

def save_products(products, filename="products.txt"):# save products
    """Save product dictonary in list form

        parameters:products where each dictonary contains name, brand, stock, cost_price and country
        name of file to save products and save in products.txt

        return products, filename="products.txt"

    """
    file = open(filename, "w")# to write in file
    for product in products:
        line = product['name'] + "," + product['brand'] + "," + str(product['stock']) + "," + str(product['cost_price']) + "," + product['country'] + "\n"
        file.write(line)
    file.close()


def Sales_product(products):
    """takes user input form customer for name,product name,quantiy and to continue buying more products

        parameters: products is a list to extract name, brand, stock, cost_price and country
        
        return: 
    """
    import datetime # to add date in invoice
    print("")
    customer_name = input("Enter Customer Name:"+"") # user input for name
    Bought = []
    Sale_=[]
    Sale_amount = 0
    while True:
        product_name = input("Enter product_name:"+"")#product_name from user input
        product = find_product(products, product_name)#when name is found find products from user input
        try:
            qty = int(input("Enter quantity:"+""))# quantity to buy
        except ValueError:
            print("invalid input, only enter integer")
            break
        if not product:
            print("Product missining")# when not found 
            continue
        
        if not qty>0:
            print("invalid negative output")
            break
        
       
        
        free = calculate_free(qty)# for buy three get one free scheme
        
        if product['stock'] < qty + free:
            print("Stock not Available" + str(product['stock']))
            continue
        
        rate = product['cost_price'] * 2# rate for Sales
        amount = qty * (product['cost_price'] * 2)#amount 
        Sale_amount += amount
        Bought.append({
            'product': product,
            'qty': qty,
            'free': free,
            'rate': rate,
            'amount': amount
            })
        product['stock'] = product['stock'] - (qty + free)# to reduce stock

        other = input("Do you want to continue")# to buy more
        if other != 'y':
            break
        
    if Bought:
        now = datetime.datetime.now()# to display date in invoice
        date_str = str(now.day) + "/" + str(now.month) + "/" + str(now.year)
        Sale_=[]
            # append in sale 
        Sale_.append("*********************************************************************************************************\n")
        Sale_.append("                                           Sales__INVOICE                                                \n")
        Sale_.append("========================================================================================================\n")
        Sale_.append("Supplier: " +customer_name+ "\n")
        Sale_.append("                                                                                       Date: "+date_str +"\n")
        Sale_.append("--------------------------------------------------------------------------------------------------------\n")
        Sale_.append("No Product                    Brand         Qty Rate   Total\n")
        Sale_.append("--------------------------------------------------------------------------------------------------------\n")

        index = 1
        for item in Bought: # write and display 
            name = item['product']['name']
            brand = item['product']['brand']
            qty =   str(item['qty'])
            rate =  str(item['rate'])
            amount= str(item['amount'])

            line = str(index)+ " "+name +"            "+brand+"        "+str(qty)+"  "+str(rate)+"   "+str(amount)+"\n"
            Sale_.append(line)
            index = index + 1

            

        Sale_.append("--------------------------------------------------------------------------------------------------------\n")
        Sale_.append("Grand Total including vat: " + str(Sale_amount)+"\n")
        Sale_.append("*********************************************************************************************************\n")

        for line in Sale_:
                print(line)
    else:
        print("products were not bought")
    save_products(products)

    return customer_name, Bought, Sale_amount

        
    
        
def Restock_product(products):# to restock product
    """takes user input form Supplier for his/her name,product name,quantiy to restock and to continue buying more products

        parameters: products is a list to extract name, brand, stock, cost_price and country

        return: Sup,Torestock,Overall_Expenses,vat_amt,total
        
    """

    print("")
    Sup = input("Enter Supplier's Name:")# Suppliers name from user
    
    Torestock=[]
    Overall_Expenses = 0
    vat_amt = 0
    total = 0
    rate = 0
    re_stock=[]
    

    while True:
        product_name = input("Enter product's name to restock:"+"")# take product name form user
        product = find_product(products,product_name)# find product
        if not product:
            print("Missining")# when name is not found
            continue
        try:
            restock_qty = int(input("Enter quantity to restock:"+""))#restock
        except ValueError:
            print("Invalid Quantity")#invalid 
            break

        if not restock_qty>0:
            print("invalid negative output")
            break
        
        amount = restock_qty * (product['cost_price'] * 2) # amount for restock
        Overall_Expenses += amount# total excluding vat
        product['stock'] = int(product['stock']) + restock_qty# restock add in product.txt
        rate=product['cost_price'] * 2# rate product
        vat_amt =  Overall_Expenses*0.13# vat amount
        total = Overall_Expenses-vat_amt

        Torestock.append({
            'product': product,
            "qty": restock_qty,
            "rate": rate,
            "amount": amount,
            "vat_amt": vat_amt,
            "Total after tax":total
        })
        other = input("Do you want to continue")# want to still restock
        if other != 'y':
            break
    now = datetime.datetime.now()# date
    date_str = str(now.day) + "/" + str(now.month) + "/" + str(now.year)# date

    if Torestock:
        re_stock.append("*********************************************************************************************************\n")
        re_stock.append("                                           RESTOCK__INVOICE                                             \n")
        re_stock.append("========================================================================================================\n")
        re_stock.append("Supplier: " + Sup + "\n")
        re_stock.append(                                                                                   "Date: " + date_str +"\n")
        re_stock.append("--------------------------------------------------------------------------------------------------------\n")
        re_stock.append("No  Product                 Brand         Qty   Rate   Total\n")
        re_stock.append("--------------------------------------------------------------------------------------------------------\n")

        index = 1
        for item in Torestock: # write and display 
            name = item['product']['name']
            brand = item['product']['brand']
            restock_qty =str(restock_qty)
            rate =  str(item['rate'])
            amount= str(item['amount'])

            line = str(index)+ " "+name +"            "+brand+"        "+str(restock_qty)+"  "+str(rate)+"   "+str(amount)+"\n"
            re_stock.append(line)
                
        re_stock.append("--------------------------------------------------------------------------------------------------------\n")
        re_stock.append("Total: " + str(Overall_Expenses) + "\n")
        re_stock.append("VAT (13%): " + str(vat_amt) + "\n")
        re_stock.append("Grand Total after VAT: " + str(total)+"\n")
        re_stock.append("*********************************************************************************************************\n")

            
        for line in re_stock:
            print(line)
    else:
        print("products were not restock")
    save_products(products)

        
    return Sup,Torestock,Overall_Expenses,vat_amt,total
    
