import datetime

print("--- Welcome to Kisan Seva Tool ---")
print("Date:", datetime.date.today())
print("---------------------------------")

name = input("Mee peru cheppandi: ")
print(f"Namaste {name} garu! Ee pantala (Crop) gurinchi telusukovali?")
crop = input("1. Vari (Paddy)\n2. Mirapa (Chilli)\n3. Market Prices\nSelect (1/2/3): ")

if crop == "1":
    print("\n[INFO] Vari panta ki ekkuva neeru avasaram.")
elif crop == "2":
    print("\n[INFO] Mirapa ki thamaaku thegulu rakunda chusukovali.")
elif crop == "3":
    print("\n[MARKET] Ivala Vari dharalu bagunnayi.")
else:
    print("\n[INFO] Thondarlo marienni details add chestham.")

