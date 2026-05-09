from django.db import models

class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField()

    # instance method
    def display_info(self):
        return f'Account of {self.name} has balance {self._balance}'
    
    # deposit
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()
            print(f'Deposited {amount}')
        else:
            print('Invalid deposit amount')

    # withdraw
    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            self.save()
            print(f'Withdrawn {amount}')
        else:
            print('Insufficient Balance')
    
    # getter
    def get_balance(self):
        return self._balance
    
    # setter
    def set_balance(self, amount):
        if amount >= 0:
            self._balance = amount
            self.save()
        else:
            print('Balance cannot be negative')