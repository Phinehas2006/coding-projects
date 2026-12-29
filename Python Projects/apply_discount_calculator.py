price = int(input("Enter your price: "))
discount = int(input("Enter your discount: "))
def apply_discount(price, discount):
    

    if not isinstance(price, (int, float)) or isinstance(price, bool):
        return 'The price should be a number'
        
    if not isinstance(discount, (int, float)) or isinstance(discount, bool):
        return 'The discount should be a number'
    if price <= 0 :
        return 'The price should be greater than 0'
    if discount < 0 or discount > 100:
        return 'The discount should be between 0 and 100'
    if discount == 0:
        return price
    else:
        discount_price = ((discount/100) * price)
        final_price = price - discount_price
        return final_price


print(f"The final price after applying the discount is: {apply_discount(price, discount):.2f}")
   