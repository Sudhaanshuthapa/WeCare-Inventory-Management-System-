import datetime



def sale_invoice(customer_name, Bought, Sale_amount, products):
    """to generate sales invoice using Sale_=[] list 
        parameters:
        customer_name is used for taking input customer name
        Bought dictonary for Process sale
        Sale_amount is used to calculate total amount 
        products is a list to extract name, brand, stock, cost_price and country
    """
    invoice_name = "invoice_" + customer_name + ".txt"# to generate invoice
    Sale_=[]
    file = open(invoice_name, "w")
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
    Sale_.append("Grand Total including VAT: " + str(Sale_amount)+"\n")
    Sale_.append("*********************************************************************************************************\n")

    file.close()

    try:
        with open(invoice_name,"w") as file:
            for l in Sale_:
                    file.write(l+"\n")
        file.close()
    except IOError:
        print("Invoice Failed")

        for line in Sale_:
            print(line)

def restock_invoice(Sup,Torestock,Overall_Expenses,vat_amt,total,products):
    """to generate sales invoice using re_stock=[] list 
        parameters:
        Sup is used for taking input customer name
        Torestock dictonary for Process sale
        Overall_Expenses is used to calculate amount before tax
        vat_amt is used to store 13% of Overall_Expenses
        total is amount to include 13% vat
        products is a list to extract name, brand, stock, cost_price and country
    """
    invoice_name = "invoice_" + Sup + ".txt"
    now = datetime.datetime.now()# to display date in invoice
    date_str = str(now.day) + "/" + str(now.month) + "/" + str(now.year)
    re_stock = []
    file = open(invoice_name, "w")

    re_stock.append("*********************************************************************************************************\n")
    re_stock.append("                                           RESTOCK__INVOICE                                             \n")
    re_stock.append("========================================================================================================\n")
    re_stock.append("Supplier: " + Sup + "\n")
    re_stock.append("                                                                                      Date: "+date_str +"\n")
    re_stock.append("--------------------------------------------------------------------------------------------------------\n")
    re_stock.append("No  Product                  Brand          Qty    Rate    Total                                        \n")
    re_stock.append("--------------------------------------------------------------------------------------------------------\n")

    index = 1
    for item in Torestock: # write and display 
        name = item['product']['name']
        brand = item['product']['brand']
        qty =   str(item['qty'])
        rate =  str(item['rate'])
        amount= str(item['amount'])

        line = str(index)+ " "+name +"            "+brand+"        "+str(qty)+"  "+str(rate)+"   "+str(amount)+"\n"
        re_stock.append(line)
        index = index + 1
        
    re_stock.append("--------------------------------------------------------------------------------------------------------\n")
    re_stock.append("Total: " + str(Overall_Expenses) + "\n")
    re_stock.append("VAT (13%): " + str(vat_amt) + "\n")
    re_stock.append("Grand Total after VAT: " + str(total)+"\n")
    re_stock.append("*********************************************************************************************************\n")

    file.close()
     
    try:
        with open(invoice_name,"w") as file:
            for line in re_stock:
                    file.write(line+"\n")
        file.close()
    except IOError:
        print("Invoice Failed")

        for line in re_stock:
            print(line)
            

