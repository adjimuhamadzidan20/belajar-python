# pewarisan (inheritance)
# parent class
class Person:
    def __init__(self, nama, umur):
        self.namaLengkap = nama
        self.umurSekarang = umur

    def infoPerkenalan(self):
        print('Halo, nama saya '+ self.namaLengkap)
        print('sekarang berusia '+ str(self.umurSekarang))

# child class
class Work(Person):
    def __init__(self, nama, umur, pekerjaan):
        super().__init__(nama, umur)
        self.pekerjaan = pekerjaan
    
    def infoPekerjaan(self):
        print('pekerjaan saat ini '+ self.pekerjaan)

person = Work('Adji', 25, 'Guru')
person.infoPerkenalan()
person.infoPekerjaan()