
def getFloatInput(prompt):
    while True:
        value = input(prompt)
        try:
            value = float(value)
            if value > 0:
                return value
            else:
                print("Please enter a number greater than 0.")
        except:
            print("That is not a valid number. Try again.")


feet = getFloatInput("Enter the number of square feet: ")
price = getFloatInput("Enter the price of paint per gallon: ")
coverage = getFloatInput("Enter the feet covered per gallon: ")
laborHoursPerGallon = getFloatInput("Enter labor hours required per gallon: ")
laborRate = getFloatInput("Enter labor charge per hour: ")

state = input("Enter the state abbreviation (CT, MA, ME, NH, RI, VT): ")

def calculateHoursOfLaborRequired(squareFeet):
    return (squareFeet / 112) * 8

def calculateCostOfPaint(price, gallons):
    return price * gallons

def getSalesTax(state):
    state = state.upper()

    if state == "CT":
        return 0.06
    if state == "MA":
        return 0.0625
    if state == "ME":
        return 0.085
    if state == "NH":
        return 0.0
    if state == "RI":
        return 0.07
    if state == "VT":
        return 0.06
    else:
        return 0.0
gallons = feet / coverage

paint_cost = calculateCostOfPaint(price, gallons)

labor_hours = calculateHoursOfLaborRequired(feet)

labor_cost = labor_hours * laborRate

tax_rate = getSalesTax(state)
tax_amount = (paint_cost + labor_cost) * tax_rate

total_cost = paint_cost + labor_cost + tax_amount


print("Gallons paint needed:", gallons)
print("Hours of labor needed:", labor_hours)
print("Cost of paint: $", format(paint_cost, '.2f'))
print("Labor cost: $", format(labor_cost, '.2f'))
print("Sales tax: $", format(tax_amount, '.2f'))
print("Total cost: $", format(total_cost, '.2f'))

