# function adalah blok program yang bisa dipakai berkali"
def salamPembuka():
    salam = 'Selamat pagi, salam sejahtera untuk kita semua'
    print(salam)

def perkenalan(nama, usia, alamat, hobi = 'tidak ada'):
    print('Halo, perkenalkan saya '+ nama)
    print('Usia saat ini yakni '+ str(usia))
    print('Alamat tinggal saya sekarang di '+ alamat)
    print('Hobi saat ini '+ hobi)

salamPembuka()
perkenalan('Adji',25,'Kota Bekasi','baca buku')