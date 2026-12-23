dollars = (input("Enter the cost of the meal($): "))
percent = (input("Enter the tip percentage you would like to give: "))

dollars = float(dollars)
percent = float(percent)

tip = dollars * (percent / 100)
print(f"Leave ${tip:.2f}" )