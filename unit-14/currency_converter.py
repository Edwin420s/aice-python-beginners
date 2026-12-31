# Unit 14 - Task 3: Currency Converter
# Convert a USD amount into multiple currencies using exchange-rate variables.

# Exchange rates per 1 USD (indicative rates)
usd_to_ngn_rate = 1550.00
usd_to_kes_rate = 129.50
usd_to_eur_rate = 0.92
usd_to_gbp_rate = 0.79

amount_usd = float(input("Enter the amount in USD: "))

amount_ngn = amount_usd * usd_to_ngn_rate
amount_kes = amount_usd * usd_to_kes_rate
amount_eur = amount_usd * usd_to_eur_rate
amount_gbp = amount_usd * usd_to_gbp_rate

print("\n" + "=" * 42)
print("          CURRENCY CONVERSION")
print("=" * 42)
print(f"Base Amount:        USD {amount_usd:,.2f}")
print("-" * 42)
print(f"Nigerian Naira:     NGN {amount_ngn:,.2f}")
print(f"Kenyan Shilling:    KES {amount_kes:,.2f}")
print(f"Euro:               EUR {amount_eur:,.2f}")
print(f"British Pound:      GBP {amount_gbp:,.2f}")
print("=" * 42)
