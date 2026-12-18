# SHAMBA CALCULATOR - Kisarawe
# Na Joseph - CSU 07104
# Kazi: Eneo, Mbegu, Mbolea, Mavuno na Faida

def shamba_calculator():
    print("=== SHAMBA CALCULATOR - Kisarawe ===")
    print("Karibu! Hebu tukokotoe shamba lako")
    print("-----------------------------------")

    # 1. VIPIMO VYA SHAMBA
    urefu = float(input("Weka urefu wa shamba (m): "))
    upana = float(input("Weka upana wa shamba (m): "))
    eneo_m2 = urefu * upana
    eneo_ekari = eneo_m2 / 4047

    print(f"\nEneo la shamba: {eneo_m2:.2f} m2")
    print(f"Eneo la shamba: {eneo_ekari:.2f} ekari")

    # 2. CHAGUA ZAO
    print("\nChagua zao unalolima:")
    print("1. Mahindi")
    print("2. Mihogo")
    print("3. Mboga (Mchicha / Spinachi)")
    print("4. Nyanya")
    chaguo = input("Weka namba (1-4): ")

    if chaguo == "1":
        zao = "Mahindi"
        mbegu_per_ekari = 10
        bei_mbegu_per_kg = 5000
        mavuno_per_ekari = 800
        bei_mavuno_per_kg = 1500
    elif chaguo == "2":
        zao = "Mihogo"
        mbegu_per_ekari = 15
        bei_mbegu_per_kg = 3000
        mavuno_per_ekari = 1200
        bei_mavuno_per_kg = 1000
    elif chaguo == "3":
        zao = "Mboga"
        mbegu_per_ekari = 2
        bei_mbegu_per_kg = 20000
        mavuno_per_ekari = 500
        bei_mavuno_per_kg = 2500
    elif chaguo == "4":
        zao = "Nyanya"
        mbegu_per_ekari = 1
        bei_mbegu_per_kg = 50000
        mavuno_per_ekari = 1000
        bei_mavuno_per_kg = 2000
    else:
        print("Chaguo sio sahihi. Tumeweka Mahindi kama default.")
        zao = "Mahindi"
        mbegu_per_ekari = 10
        bei_mbegu_per_kg = 5000
        mavuno_per_ekari = 800
        bei_mavuno_per_kg = 1500

    print(f"\nUmechagua: {zao}")

    # 3. MBEGU
    kg_mbegu = mbegu_per_ekari * eneo_ekari
    gharama_mbegu = kg_mbegu * bei_mbegu_per_kg
    print("\n--- MBEGU ---")
    print(f"Unahitaji mbegu: {kg_mbegu:.2f} kg")
    print(f"Gharama ya mbegu: {gharama_mbegu:,.0f} TZS")

    # 4. MBOLEA
    kg_mbolea = 50 * eneo_ekari
    gharama_mbolea = kg_mbolea * 3500
    print("\n--- MBOLEA ---")
    print(f"Unahitaji mbolea: {kg_mbolea:.2f} kg")
    print(f"Gharama ya mbolea: {gharama_mbolea:,.0f} TZS")

    # 5. GHARAMA NYINGINE
    gharama_kazi = float(input("\nWeka gharama ya kazi / jembe (TZS): "))
    gharama_nyingine = float(input("Weka gharama nyingine (usafiri n.k) (TZS): "))
    jumla_gharama = gharama_mbegu + gharama_mbolea + gharama_kazi + gharama_nyingine

    # 6. MAVUNO NA FAIDA
    jumla_mavuno = mavuno_per_ekari * eneo_ekari
    mapato = jumla_mavuno * bei_mavuno_per_kg
    faida = mapato - jumla_gharama

    print("\n==============================")
    print("   RIPOTI YA MWISHO YA SHAMBA")
    print("==============================")
    print(f"Zao: {zao}")
    print(f"Eneo: {eneo_ekari:.2f} ekari ({eneo_m2:.0f} m2)")
    print(f"Jumla ya gharama: {jumla_gharama:,.0f} TZS")
    print(f"Mavuno yanayotarajiwa: {jumla_mavuno:.0f} kg")
    print(f"Mapato yanayotarajiwa: {mapato:,.0f} TZS")
    print(f"Faida / Hasara: {faida:,.0f} TZS")

    # 7. USHAURI
    print("\n--- USHAURI ---")
    if eneo_m2 < 1000:
        print("Shamba dogo - faa kwa mboga / nyanya")
    elif eneo_m2 < 5000:
        print("Shamba la kati - faa kwa mahindi / mihogo")
    else:
        print("Shamba kubwa - faa kwa kilimo cha biashara")

    if faida > 0:
        print(f"Hongera! Unatarajia faida ya {faida:,.0f} TZS")
    else:
        print("Tahadhari: Unatarajia hasara. Punguza gharama au ongeza bei ya kuuza.")

    # 8. HIFADHI RIPOTI
    hifadhi = input("\nUnataka kuhifadhi ripoti kwenye file? (ndiyo/hapana): ")
    if hifadhi.lower() == "ndiyo":
        with open("ripoti_shamba.txt", "w") as f:
            f.write("RIPOTI YA SHAMBA\n")
            f.write(f"Zao: {zao}\n")
            f.write(f"Eneo: {eneo_ekari:.2f} ekari\n")
            f.write(f"Gharama: {jumla_gharama:,.0f} TZS\n")
            f.write(f"Mapato: {mapato:,.0f} TZS\n")
            f.write(f"Faida: {faida:,.0f} TZS\n")
        print("Ripoti imehifadhiwa kama ripoti_shamba.txt")

    print("\nAsante kwa kutumia Shamba Calculator!")

shamba_calculator()
