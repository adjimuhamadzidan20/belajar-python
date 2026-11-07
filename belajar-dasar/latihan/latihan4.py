stokTiket = 3
nama = input('Masukan nama anda: ')

if stokTiket > 0:
    print('Selamat '+ nama +', anda berhasil mendapatkan tiket!')
    stokTiket -= 1
else:
    print('Maaf, stok tiket sudah abis')

