def fraction_product_box_price  (price, amount):
    try:
        price = float(price)
    except:
        print("The product price isn't a valid number, that is the value on the variable 'price': " + price)
        raise Exception

    fraction_product_box_price = price / amount
    return round(fraction_product_box_price, 2)
