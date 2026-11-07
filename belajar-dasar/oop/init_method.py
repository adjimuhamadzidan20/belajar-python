# init method
class Person:
    def __init__(self, nama, umur = 15):
        self.nama = nama
        self.umur = umur
    
    def salam(self):
        return 'Selamat pagi'

    def perkenalan(self):
        print(self.salam())
        print('Halo, nama saya '+ self.nama)
        print('sekarang berusia '+ str(self.umur))
      
person1 = Person('Adji')
person1.perkenalan()