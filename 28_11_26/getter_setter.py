class Account:
    def __init__(self):
        self.__balance = 0 # Private Var
    
    def get_balance(self): #getter
        return self.__balance
    
    def set_balance(self , amount): # Setter with validation
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid amount!")

acc = Account()
acc.set_balance(5000)
print(acc.get_balance()) 
