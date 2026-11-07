# list collection
# dalam bahasa program lain disebutnya Array
# list = bisa diubah isinya []
# tuple = tdk bisa diubah isinya ()
# set = tdk bisa akses di index tertentu {}

namaHari = ['senin','selasa','rabu','kamis','jumat','sabtu','minggu']
namaBulan = {'januari','februari','maret'}

# print(len(namaHari))
# print(len(namaBulan))
# namaBulan.append('april')
namaBulan.add('april')
namaBulan.add('mei')
print(namaBulan)

if 'maret' in namaBulan:
    print('maret ada dalam list')
else:
    print('maret tidak ada dalam list')