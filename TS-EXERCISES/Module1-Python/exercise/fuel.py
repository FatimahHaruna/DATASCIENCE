def main():
    while True:
        try:
            fraction = input("Fraction: ")
            percent = convert(fraction)
            
            if percent <= 1:
                print("E")
            elif percent >= 99:
                print("F")
            else:
                print(f"{percent}%")
            break
        except (ValueError, ZeroDivisionError):
            pass
        
def convert(fraction):
    numerator, denominator = fraction.split("/")
    numerator = int(numerator) 
    denominator = int(denominator)
    
    percent = (numerator / denominator) * 100
    
    if numerator > denominator:
        raise ValueError
    
    return round(percent)

main()