import functions_account as account
import functions_receipt as receipt
from new_order import New_uuuorder

class Account(New_uuuorder):

    def __init__(self, table, waiter):
        super().__init__(table, waiter)
    def __init__(self, name, manager, location, vat, vat_loc, call) -> None:
        self.name = name
        self.manager = manager
        self.location = location
        self.vat = vat
        self.vat_loc = vat_loc
        self.call = call
    
    def receipt(self, items, prices):
        receipt.gen_receipt(self, items, prices)

    def new_order(self):
        x = New_uuuorder('p26','odysseas')
        class item:
            name = "coca cola",
            code = 1232434,
            price = 13.17
        x.add(item)
        return x




#ΤΕΣΤ
account1 = Account('mango', 'thanos', 'nikiti', '123456789', 'nikitas', '1234567890')

x = account1.new_order()
print(x.sum)

    