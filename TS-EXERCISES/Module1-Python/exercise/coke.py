amountdue = 50

while amountdue > 0:
    print(f"Amount Due: {amountdue}")
    coin = int(input("Insert Coin: "))
    if coin in [25, 10, 5]:
        amountdue -= coin
    else:
        print("Invalid coin. Please insert a valid coin (5, 10, or 25 cents).")
        
    if amountdue == 0:
        print("Change Owed: 0")