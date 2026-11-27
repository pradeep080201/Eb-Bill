# EB - TNEB Bill Calculation


consumer_name = input("Enter consumer name: ")
units = int(input("Enter units consumed: "))

tariff_types = ["Domestic", "Commercial"]
print("Tariff Types:", tariff_types)
subsidy_details = (100, 20)
print("Subsidy for Domestic:", subsidy_details[0])
print("Subsidy for Commercial:", subsidy_details[1])
tariff = input("Enter,tariff(Domestic/Commercial): ")
if tariff == "Domestic":
    rate = 5
    subsidy = subsidy_details[0]
else:
    rate = 8
    subsidy = subsidy_details[1]

bill_amount = units * rate
final_bill = bill_amount - subsidy


print("\n--- TNEB EB BILL ---")
print("Consumer Name:", consumer_name)
print("Tariff Type:", tariff)
print("Units Consumed:", units)
print("Rate per Unit:", rate)
print("Bill Amount:", bill_amount)
print("Subsidy:", subsidy)
print("Final Bill:", max(0, final_bill))

