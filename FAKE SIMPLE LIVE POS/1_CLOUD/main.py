#-*- coding:UTF-8 -*-
import asyncio, json, os

import functions_receipt as receipt


class Account():

    def __init__(self, table, waiter):
        super().__init__(table, waiter)
    def __init__(self, name, manager, location, vat, call, am, am_name) -> None:
        self.name = name
        self.manager = manager
        self.location = location
        self.vat = vat
        self.call = call
        self.am = am
        self.am_name = am_name
    
    def receipt(self, items, prices):
        receipt.gen_receipt(self, items, prices)

    def new_order(self, item):
        x=0


directory = '1_CLOUD/DataBase/accounts'
for filename in os.listdir(directory):
    with open(directory+'/'+filename, 'r') as f:
        info = json.load(f)

        globals()[filename[:-5]] = Account(info['name'], info['manager'], info['location'], info['vat'], info['call'], info['am'], info['am_name'])










async def main():
    close_server = True
    while close_server:
        x = 0; y = 1
        



























asyncio.run(main())