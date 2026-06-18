# Zakat Calculator

wealth = float(input("Enter your total wealth: Rs. "))

zakat_rate = 2.5
zakat = wealth * 0.025
remaining_wealth = wealth - zakat

print("\n----- Zakat Calculation Report -----")
print("Total Wealth: Rs.", wealth)
print("Zakat Rate:", zakat_rate, "%")
print("Zakat Amount: Rs.", zakat)
print("Remaining Wealth After Zakat: Rs.", remaining_wealth)

print("\nMay Allah accept your Zakat and bless your wealth.")