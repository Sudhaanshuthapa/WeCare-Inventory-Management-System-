def read_products(filename="products.txt"):
    products = []
    file = open(filename, "r")#Opens file in readmode
    for line in file:
        line = line.replace('\n', '') 
        parts = line.split(",")
        if len(parts) == 5:
            name = parts[0].replace('"', '').replace("'", "").replace('\n', '') # replace comma
            brand = parts[1].replace('"', '').replace('\n', '')
            stock = int(parts[2].replace(" ", "").replace('\n', ''))
            cost_price = float(parts[3].replace(" ", "").replace('\n', ''))
            country = parts[4].replace('"', '').replace('\n', '')
            product = {
                "name": name,
                "brand": brand,
                "stock": stock,
                "cost_price": cost_price,
                "country": country
            }
            products.append(product)
    file.close()
    return products
products = read_products("products.txt")

def display_products(products, selected_product):# to display products
    """display product shows product.txt in table form
       parameters:
       products list which appennds product
       selected_products to display product through product name
    """
    print("-" * 75)# to print pattern
    print("-" * 75)# to print pattern
    print("No"+"     "+"Name"+"                  "+"Brand"+"    "+"Stock"+"    "+"Price"+"   "+"Country")
    print("-" * 75)
    for i, product in enumerate(products, 1):
        name = product['name']
        brand = product['brand']
        stock = str(product['stock'])
        cost_price = str(int(product['cost_price'] * 2))
        country = product['country']
        line = str(i)+","+name+","+brand+","+stock+","+cost_price+","+country
        items = line.split(",")
        print(items[0]+"     "+items[1]+"      "+items[2]+"     "+items[3]+"     "+items[4]+"     "+items[5])
        print("-" * 75)
    print("Your Product Selection")
    print("Product Name:"+" "+selected_product['name'])
    print("Brand:"+" "+selected_product['brand'])
    print("Stock:"+" "+str(selected_product['stock']))
    print("Selling Price:"+" "+str(selected_product['cost_price']*2))
    print("Country:"+" "+selected_product['country'])

