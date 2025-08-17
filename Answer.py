def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    Only apply the discount if it is 20% or higher.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price, discount_amount
    else:
        return price, 0


# Prompt the user for input
price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# Calculate final price and savings
final_price, saved_amount = calculate_discount(price, discount_percent)

# Print results
if discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
    print(f"You saved: {saved_amount:.2f}")
else:
    print(f"No discount applied. Final price: {final_price:.2f}")
