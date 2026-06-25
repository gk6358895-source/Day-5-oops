class car:
    def BMW(self):#public
        print("open door")
        print("closs the door")
        self._accleration()

    def _accleration(self):#protected
        print("Raise the accleration")
        self.__engine()
       
    def __engine(self):#private
        print("Battery")   

car=car()
car.BMW()


'''
#public
normal ala namma oru function aa call pannuna athu vanthu public nu solluvanga
#protected
protectedna eanna na _(under score )use use pannurathu ku peru the namma protected niu solluvanga
  itha normal call pannalam ana athun panna koodathu apdi call pannuna athu problam varathu ana
  athu vanthu proper form aa irukathu so itha under score use pannuvanga
#private
this is same as an the protected ana itha velila call panna mudiyathu apdi pannu na error varum
'''