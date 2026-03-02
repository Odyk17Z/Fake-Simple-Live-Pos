#from main import Account

class New_uuuorder:

    def __init__(self, table, waiter):
        self.table = table
        self.waiter = waiter
        self.sum = 0
        self.L_items = []
        self.L_item_codes = []
        self.L_item_again = []
        self.times = 0

    def add(self, item):

        if item.code not in self.L_item_codes:
            self.L_items.append(item.name)
            self.L_item_codes.append(item.code)
            self.sum += item.price
        else:
            self.L_item_again.append(item.code)

    def remove(self, item):

        if item.code in self.L_item_again:
            self.L_item_again.remove(item.code)
            return
        
        position = self.L_item_codes.index(item.code)
        self.L_item_codes.pop(position)
        self.L_item_codes.pop(position)
        self.sum -= item.price
        del item

    def remove_all(self, item):

        position = self.L_item_codes.index(item.code)
        self.L_item_codes.pop(position)
        self.L_item_codes.pop(position)

        j = 1
        for i in self.L_item_again:
            if i == item.code:
                self.L_item_again.remove(i)
                j += 1

        self.sum -= item.price*j
        del item