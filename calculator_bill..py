bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10 , 20 , or 15, 12 "))
spit_bill = int(input("How many people to split the bill? "))

tip_as_percent = tip / 100
total_tip = bill * tip_as_percent
total_bill = bill + total_tip
formula = total_bill / spit_bill


print(f"Each person should pay ${round(formula, 2)}")