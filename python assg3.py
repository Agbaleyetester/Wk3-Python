# Price and Discount Percent Cal
 def calculate_discount(price, discount_percent):
     if discount_percent >= 20:
       #calculate the discount amount
       discount_amount = (discount_amount/100) * price
       #calculate the final price
       final_price = price - discount_amount
       return final_price
     else:
         #Return the original price if discount is less than 20%
         return price

price = 100
discount = 25
final_price = calculate_discount(price, discount)
print(f"Final price after discount: {final_price}")


# Question 2 

def calculate_discount(price, discount_percent):
     if discount_percent >= 20:
       #calculate the discount amount
       discount_amount = (discount_amount/100) * price
       #calculate the final price
       final_price = price - discount_amount
       return final_price
     else:
         #Return the original price if discount is less than 20%
         return price

# Prompt User for Input
price = float(input("Enter the original price: "))
discount = float(input("Enter the discount percentage: "))

#Calculate the final price
final_price = calculate_discount(price, discount)

#Print the final price
if final_price == price:
    print(f"No discount was applied. The pricer remains: {final_price: .2f}")
else:
    print(f"A discount of {discount}% was applied. The final price is: {final_price: .2f}")
