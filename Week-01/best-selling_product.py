sales = [
    {"product": "Mouse", "quantity": 2},
    {"product": "Keyboard", "quantity": 5},
    {"product": "Mouse", "quantity": 4},
    {"product": "Monitor", "quantity": 3}
]
def best_selling_product(sales):
    my_dict={}
    for item in sales:
        product = item["product"]
        quantity = item["quantity"]
        if product not in my_dict:
            my_dict[product] = quantity
        else:
            my_dict[product]+= quantity
    max_quantity = 0
    best_product = None
    for item in my_dict:
        
        if my_dict[item] > max_quantity:
            max_quantity = my_dict[item]
            best_product = item

    return best_product

assert best_selling_product(sales) == "Mouse"

assert best_selling_product([]) is None

assert best_selling_product([
    {"product": "Book", "quantity": 3},
    {"product": "Pen", "quantity": 3}
]) == "Book"

assert best_selling_product([
    {"product": "A", "quantity": 2},
    {"product": "B", "quantity": 5},
    {"product": "A", "quantity": 4}
]) == "A"

print("All tests passed!")

