# SHAMBA CALCULATOR v3.1 - FINAL - Mazao YOTE ya Tanzania
# Na Joseph - CSU 07104
# Mazao 40: Chakula + Biashara + Matunda Yote

M2_PER_EKARI = 4047

MAZAO = {
    "1": ("Mahindi", "shamba", 10, 5000, 800, 1500),
    "2": ("Mpunga", "shamba", 20, 4000, 1200, 2000),
    "3": ("Mihogo", "shamba", 15, 3000, 1200, 1000),
    "4": ("Viazi Mviringo", "shamba", 400, 1500, 2500, 1200),
    "5": ("Viazi Vitamu", "shamba", 20, 2000, 1500, 1000),
    "6": ("Mtama", "shamba", 8, 3000, 500, 1800),
    "7": ("Uwele", "shamba", 5, 4000, 400, 2500),
    "8": ("Maharage", "shamba", 25, 3500, 600, 3000),
    "9": ("Kunde", "shamba", 12, 4000, 400, 3500),
    "10": ("Karanga", "shamba", 30, 3000, 500, 3500),
    "11": ("Soya", "shamba", 25, 4000, 600, 2500),
    "12": ("Dengu (Choroko)", "shamba", 15, 5000, 500, 4000),
    "13": ("Mboga (Mchicha)", "shamba", 2, 20000, 500, 2500),
    "14": ("Nyanya", "shamba", 1, 50000, 1000, 2000),
    "15": ("Vitunguu Majani", "shamba", 5, 15000, 800, 2500),
    "16": ("Karoti", "shamba", 3, 25000, 1000, 2000),
    "17": ("Pilipili (Chili/Hoho)", "shamba", 1, 40000, 600, 5000),
    "18": ("Bamia", "shamba", 8, 10000, 700, 2500),
    "19": ("Kabichi", "shamba", 1, 30000, 1200, 1500),
    "20": ("Tangawizi", "shamba", 200, 2000, 3000, 3000),
    "21": ("Vitunguu Saumu", "shamba", 100, 5000, 1500, 10000),
    "22": ("Alizeti", "shamba", 8, 4000, 600, 1800),
    "23": ("Ufuta (Sesame)", "shamba", 4, 6000, 300, 4000),
    "24": ("Pamba", "shamba", 12, 5000, 500, 2200),
    "25": ("Miwa", "shamba", 1000, 500, 3000, 800),
    "26": ("Parachichi", "mti", 0, 0, 200, 1500),
    "27": ("Komamanga", "mti", 0, 0, 50, 3000),
    "28": ("Maembe", "mti", 0, 0, 300, 1000),
    "29": ("Ndizi", "mti", 0, 0, 80, 800),
    "30": ("Machungwa", "mti", 0, 0, 250, 800),
    "31": ("Mapapai", "mti", 0, 0, 40, 2000),
    "32": ("Nanasi", "mti", 0, 0, 30, 2500),
    "33": ("Tikiti Maji", "shamba", 3, 20000, 1500, 1500),
    "34": ("Zabibu", "mti", 0, 0, 30, 5000),
    "35": ("Limao / Ndimo", "mti", 0, 0, 500, 500),
    "36": ("Fenesi (Jackfruit)", "mti", 0, 0, 40, 5000),
    "37": ("Passion / Pasheni", "mti", 0, 0, 100, 1500),
    "38": ("Chai", "mti", 0, 0, 20, 1200),
    "39": ("Kahawa", "mti", 0, 0, 15, 4000),
    "40": ("Korosho", "mti", 0, 0, 25, 3000),
}

def uliza_namba(swali, default=None):
    while True:
        jibu = input(swali).strip()
        if jibu == "" and default is not None:
            return default
        try:
            thamani = float(jibu)
            if thamani < 0:
                print("Andika namba kubwa kuliko 0.")
                continue
            return thamani
        except ValueError:
            print("Andika namba tu, sio herufi. Jaribu tena.")

def chagua_zao():
    print("\n--- CHAGUA ZAO (1-40) ---")
    print("NAFAKA: 1 Mahindi, 2 Mpunga, 3 Mihogo, 4 Viazi Mviringo, 5 Viazi Vitamu, 6 Mtama, 7 Uwele")
    print("KUNDE: 8 Maharage, 9 Kunde, 10 Karanga, 11 Soya, 12 Dengu")
    print("MBOGA: 13 Mboga, 14 Nyanya, 15 Vitunguu Majani, 16 Karoti, 17 Pilipili, 18 Bamia, 19 Kabichi")
    print("BIASHARA: 20 Tangawizi, 21 Saumu, 22 Alizeti, 23 Ufuta, 24 Pamba, 25 Miwa")
    print("MATUNDA/MITI: 26 Parachichi, 27 Komamanga, 28 Maembe, 29 Ndizi, 30 Machungwa")
    print("31 Mapapai, 32 Nanasi, 33 Tikiti, 34 Zabibu, 35 Limao, 36 Fenesi, 37 Pasheni")
    print("38 Chai, 39 Kahawa, 40 Korosho")
    while True:
        chaguo = input("Weka namba: ").strip()
        if chaguo in MAZAO:
            return MAZAO[chaguo]
        print("Chaguo sio sahihi. Weka 1 hadi 40.")

def shamba_calculator():
    print("\n=== SHAMBA CALCULATOR v3.1 - Tanzania Yote ===")
    urefu = uliza_namba("Weka urefu wa shamba (m): ")
    upana = uliza_namba("Weka upana wa shamba (m): ")
    eneo_m2 = urefu * upana
    eneo_ekari = eneo_m2 / M2_PER_EKARI
    print(f"\nEneo: {eneo_m2:.2f} m2 = {eneo_ekari:.2f} ekari")

    zao, aina, mbegu_per_ekari, bei_mbegu, mavuno_per_ekari, bei_mavuno = chagua_zao()
    print(f"\nUmechagua: {zao}")

    if aina == "mti":
        print(f"\n--- {zao.upper()} (Mti / Muda Mrefu) ---")
        miti = int(uliza_namba("Miti / Vichaka vingapi? "))
        mavuno_per_mti = uliza_namba(f"Mavuno kwa mti (kawaida {mavuno_per_ekari}) - Bonyeza Enter kutumia kawaida: ", default=mavuno_per_ekari)
        bei_per_kipande = uliza_namba(f"Bei kwa kg / tunda (kawaida {bei_mavuno}) - Bonyeza Enter: ", default=bei_mavuno)
        gharama_per_mti = uliza_namba("Gharama kwa mti kwa mwaka (TZS): ")
        jumla_mavuno = miti * mavuno_per_mti
        mapato = jumla_mavuno * bei_per_kipande
        jumla_gharama = miti * gharama_per_mti
        mavuno_str = f"{jumla_mavuno:.0f} kg / tunda"
        mbegu_str = f"Miti {miti:.0f}"
    else:
        kg_mbegu = mbegu_per_ekari * eneo_ekari
        gharama_mbegu = kg_mbegu * bei_mbegu
        print("\n--- MBEGU ---")
        print(f"Unahitaji mbegu: {kg_mbegu:.2f} kg")
        print(f"Gharama ya mbegu: {gharama_mbegu:,.0f} TZS")
        kg_mbolea_per_ekari = uliza_namba("Mbolea kg ngapi kwa ekari? (kawaida 50) - Bonyeza Enter: ", default=50)
        bei_mbolea = uliza_namba("Bei ya mbolea kwa kg (TZS): ")
        kg_mbolea = kg_mbolea_per_ekari * eneo_ekari
        gharama_mbolea = kg_mbolea * bei_mbolea
        print(f"Mbolea: {kg_mbolea:.2f} kg = {gharama_mbolea:,.0f} TZS")
        gharama_kazi = uliza_namba("Gharama ya kazi / jembe (TZS): ")
        gharama_nyingine = uliza_namba("Gharama nyingine (usafiri n.k) (TZS): ")
        jumla_gharama = gharama_mbegu + gharama_mbolea + gharama_kazi + gharama_nyingine
        jumla_mavuno = mavuno_per_ekari * eneo_ekari
        mapato = jumla_mavuno * bei_mavuno
        mavuno_str = f"{jumla_mavuno:.0f} kg"
        mbegu_str = f"{kg_mbegu:.2f} kg mbegu"

    faida = mapato - jumla_gharama

    print("\n==============================")
    print("   RIPOTI YA MWISHO YA SHAMBA")
    print("==============================")
    print(f"Zao: {zao} | Eneo: {eneo_ekari:.2f} ekari ({eneo_m2:.0f} m2)")
    print(f"Mbegu / Miti: {mbegu_str}")
    print(f"Jumla Gharama: {jumla_gharama:,.0f} TZS")
    print(f"Mavuno: {mavuno_str}")
    print(f"Mapato: {mapato:,.0f} TZS")
    print(f"Faida / Hasara: {faida:,.0f} TZS")

    print("\n--- USHAURI ---")
    if eneo_m2 < 1000:
        print("Shamba dogo - faa kwa mboga / nyanya / pilipili / nanasi")
    elif eneo_m2 < 5000:
        print("Shamba la kati - faa kwa mahindi / mihogo / kunde + miti michache ya parachichi pembeni")
    else:
        print("Shamba kubwa - faa kwa kilimo cha biashara + miti ya matunda (parachichi, komamanga, korosho)")

    if faida > 0:
        print(f"Hongera! Faida ya {faida:,.0f} TZS")
    else:
        print("Tahadhari: Hasara. Punguza gharama au ongeza bei ya kuuza.")

    hifadhi = input("\nHifadhi ripoti? (ndiyo/hapana): ").lower().strip()
    if hifadhi == "ndiyo":
        with open("ripoti_shamba.txt", "a", encoding="utf-8") as f:
            f.write(f"\n--- {zao} | {eneo_ekari:.2f} ekari | Gharama: {jumla_gharama:,.0f} | Mapato: {mapato:,.0f} | Faida: {faida:,.0f} ---\n")
        print("Ripoti imehifadhiwa.")
    print("\nAsante kwa kutumia Shamba Calculator!")

while True:
    shamba_calculator()
    tena = input("\nKokotoa shamba lingine? (ndiyo/hapana): ").lower().strip()
    if tena != "ndiyo":
        print("Kwaheri! Kilimo ni biashara.")
        break