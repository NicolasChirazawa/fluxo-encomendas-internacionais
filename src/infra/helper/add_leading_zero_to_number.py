from decimal import Decimal

def add_leading_zero_to_number (number_decimal, places = 2):
    # Leading zero the number in two numbers on the decimal part

    number_decimal = Decimal(number_decimal)
    decimal_places  = (1 / 10**places)

    number_decimal = number_decimal.quantize(Decimal(str(decimal_places)))
    return number_decimal
