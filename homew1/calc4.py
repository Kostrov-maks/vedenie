
class Walet:
    """
кошелек в который можно добавлять,удалять, конвенртировать валюты
    """
    def __init__ (self):
        self.balance = {}
        self.rates = {
            "USD": {"EUR": 0.92, "RUB": 90},  
            "EUR": {"USD":1.08, "RUB": 98},
            "RUB": {"USD": 0.011, "EUR":0.01}
        }


    def add_money(self,valut, amount): # добавление валюты в кошелек
        valut = valut.upper()
        if valut not in self.balance:
            self.balance[valut] = 0
        self.balance[valut]+=amount 
        print(f"добавленно {amount} {valut}")
        


    def convector(self, valut, amount, valut2): 
        """
        обмен валют внутри кошелька
        valut = влюта с которой меняем
        valut2 = валюта на которую меняем
        """
        valut = valut.upper()
        valut2 = valut2.upper()
        if valut2 not in self.balance:
            self.balance[valut2] = 0
        if valut not in self.balance:
                    self.balance[valut] = 0
        if valut not in self.rates or valut2 not in self.rates:
             print("Такого обмена нет!!")
        else:
            if self.balance[valut]>=amount:
                self.balance[valut2] += self.rates[valut][valut2]*amount
                self.balance[valut]-=amount
                print(f"поменяли {amount} {valut} на {valut2}")
            else:
                print("у вас недостаточно валюты!")


    def lose_money(self,valut,amount):
         valut = valut.upper()
         if valut not in self.balance:
              self.balance[valut] = 0
         if self.balance[valut] < amount:
        
              print("Недостаточно валюты в кошельке")
         else:
            self.balance[valut] -= amount
            print(f"удалили {amount} {valut} с кошелька")
            


my_Wallet = Walet()
my_Wallet.add_money("usd", 100)
my_Wallet.convector("usd",100,"rub")
my_Wallet.lose_money("rub", 1000)
print(my_Wallet.balance)
