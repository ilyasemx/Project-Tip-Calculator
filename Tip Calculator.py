print("welcome to the tip calculator!")
bill = float(input("what was the total bill ? $"))
tip = int(input("how much tip would you like to give? 10 , 12 or 15 ?"))
people = int(input("how many people are doing ?"))
bill_with_tip = tip / 100 * bill + bill
bill_with_amount = bill_with_tip / people
bill_with_amount = round(bill_with_amount, 2)
print(f"Each person should pay: $ {bill_with_amount}")
