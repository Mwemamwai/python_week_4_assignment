def calculate_discount(price, discount_percent):
    
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# user inputs
price = 2000
discount_percent = 10
discount_amount = price * (discount_percent / 100)
final_price = price - discount_amount

#  result
if discount_percent >= 20:

   print(final_price)
else:
   print(price)


   
        
