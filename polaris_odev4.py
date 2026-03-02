# class Rocket:
#     def __init__(self,isim,yakit):
#         self.isim=isim
#         self.yakit=yakit
#         pass
#     def yakitDoldur(self):
#         n=int(input("Eklenilecek yakıt miktarını giriniz:"))
#         self.yakit+=n
#         print(f"Yeni seviye: {self.yakit}")
#     def firlat(self):#burdaki while sayesinde onun üstüne gelesiye kadar yakıt katabilcem
#         while self.yakit<10:
#             print("Yetersiz yakıt miktarı")
#             self.yakitDoldur()

#         print("Roket başarıyla fırlatıldı! 🌍 -> 🌕")
#         self.yakit-=10
# def get_rocket():
#     isim=input("Roketin ismi:")
#     yakit=int(input("Yakıt seviyesi:"))
#     return Rocket(isim,yakit)
# def main():
#     rocket=get_rocket()
#     rocket.firlat()
# main()

class Asistan:
    def __init__(self,isim):#eğlence olsun diye rapor sayısı da ekledim
        self.isim=isim
        self.islem_sayisi=0
        self.rapor_sayisi=0
    def selam_ver(self,kullanıcı_adi):
        kullanıcı_adi=input("Kullanıcı adınızı giriniz:")
        print(f"Merhaba {kullanıcı_adi},ben {self.isim}")
        self.islem_sayisi+=1
    def durum_raporu(self):
        self.islem_sayisi+=1
        self.rapor_sayisi+=1
        print(f"Bugün bu yazı dahil {self.islem_sayisi} kadar işlem yaptım ve {self.rapor_sayisi} kadar rapor verdim")
def get_ai():
    isim=input("Chatbot'un ismi:")
    return Asistan(isim)
def main():
    asistan=get_ai()

    while 1:
        secim=int(input("Selam verdirmek için 1'e,rapor için 2'ye basınız"))        
        if secim==1:
            asistan.selam_ver("Yunus")
        elif secim==2:
            asistan.durum_raporu()
        else:
            print("Geçersiz")
main()

        
