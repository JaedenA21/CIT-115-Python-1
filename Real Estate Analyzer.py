def getFloatInput(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Enter a number.")

def getMedian(numbers):
    numbers.sort()
    n = len(numbers)
    mid = n // 2
    if n % 2 == 1:
        return numbers[mid]
    else:
        return (numbers[mid - 1] + numbers[mid]) / 2

def main():
    sales = []

    while True:
        sales.append(getFloatInput("Enter property sales value: "))
        more = input("Enter another value Y or N: ").strip().upper()
        while more not in ['Y','N']:
            more = input("Please enter Y or N: ").strip().upper()
        if more == 'N':
            break

    sales.sort()
    print("\nSales values (sorted):")
    for s in sales:
        print(f"${s:,.2f}")

    total = sum(sales)
    print(f"\nMinimum: ${sales[0]:,.2f}")
    print(f"Maximum: ${sales[-1]:,.2f}")
    print(f"Total: ${total:,.2f}")
    print(f"Average: ${total/len(sales):,.2f}")
    print(f"Median: ${getMedian(sales):,.2f}")
    print(f"Commission (3%): ${total*0.03:,.2f}")

if __name__ == "__main__":
    main()


