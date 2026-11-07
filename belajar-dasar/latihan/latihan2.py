def hitungOngkir(kota, berat):
    tarifPerKG = {
        'Jakarta': 10000,
        'Bandung': 12000,
        'Surabaya': 15000
    }

    if kota in tarifPerKG:
        ongkir = berat * tarifPerKG[kota]
        print("Ongkir ke "+ kota +" untuk "+ str(berat) +"kg adalah Rp. "+ str(ongkir))
    else:
        print('Kota belum tersedia')

hitungOngkir('Bekasi', 20)
