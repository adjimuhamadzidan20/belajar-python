namaBulan = ['januari','februari','maret']
namaBulan.append('april')

# perulangan for
for bulan in namaBulan:
    print(bulan)

# perulangan while
angka = 0
jumlahData = len(namaBulan)
while angka < jumlahData:
    print(namaBulan[angka])
    angka += 1

# perulangan for in range
for x in range(1, 6):
    print(x)
