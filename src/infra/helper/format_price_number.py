from decimal import Decimal

from .add_leading_zero_to_number import add_leading_zero_to_number

def format_price_number (number):

    number = Decimal(number)
    number = round(number, 2)
    number = add_leading_zero_to_number(number)
    number = Decimal(number)

    return number
