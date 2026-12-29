from decimal import Decimal

from infra.helper.search_value_dict   import search_value_dict_valid, search_value_dict_conflict
from infra.helper.format_price_number import format_price_number

def calculate_product_invoice_price_list (code_list, product_list):
    sum_prices = 0

    for code in code_list:
        price = 0

        # É necessário, infelizmente, replicar a lógica de cálculo da invoice por assumir que o usuário pode não preencher o valor, e como padrão do código, tudo deve ser calcular para possuir os dados gerais, e como o cálculo está no processo de construção dos dados, eu não o tenho ainda, gerando dois possíveis problemas, cada um numa solução diferente: quebrar a lógica da main, evitando a replicação dessa lógica, fazer o réplica da lógica, gerando um cálculo O(n²)

        keys = [code, "INVOICE", "price"]
        price = search_value_dict_valid(product_list, keys)

        if price is None:
            keys = [code, "PURCHASE", "PAYMENT"]
            price_composition = search_value_dict_conflict(product_list, keys)

            price = Decimal(price_composition["price"]) + Decimal(price_composition["tax"] + Decimal(price_composition["local_ship"]))

        try:
            price = format_price_number(price)
            sum_prices += price
        except:
            print("Value isn't a number")
            raise Exception

    return sum_prices
