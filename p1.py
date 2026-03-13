Menu={
    "chai":50,
    "paratha":70,
    "egg":80,
}

order={
    "chai":2,
    "paratha":1,
    "egg":3,
}



def calc_price(Order):
    bill=0
    for key,value in Order.items():
        if(key=="chai"):
            bill+=value*50

        if(key=="paratha"):
            bill+=value*70
        if(key=="egg"):
            bill+=value*80

    return bill

def print_menu(order):
    total=0
    for item,quantity in order.items():
        price=Menu[item]
        subt=price*quantity
        total+=subt
        print(f"Item is: {item} quantity is: {quantity} subtotal is: {subt}")

    print(f"grand total is: {total}")

print_menu(order)


        