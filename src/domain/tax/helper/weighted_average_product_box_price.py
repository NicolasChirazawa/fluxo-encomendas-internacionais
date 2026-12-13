def weighted_average_product_box_price (product_price, products_box_full_price, reference_value):
    weigthed_average_value = 0

    try:
        percent_value = float(product_price)/ float(products_box_full_price)
        weigthed_average_value = float(reference_value) * percent_value
    except:
        print("Value isn't a number")
        raise Exception

    return round(weigthed_average_value, 2)
