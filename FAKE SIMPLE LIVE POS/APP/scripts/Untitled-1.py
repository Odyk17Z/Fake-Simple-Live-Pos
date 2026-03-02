txts = "ΛΙΑΝΙΚΗΝ ΑΠΟΔΕΙΞΗ ΠΩΛΗΣΗΣ\nMANGO Beach Bar\nΑΘΑΝΑΣΙΟΣ ΤΖΟΓΑΝΟΣ\nΑκτή Καλογριάς\nΑ.Φ.Μ. 1234789459 - ΔΟΥ ΠΟΛΥΓΥΡΙΟΥ\nΤΗΛ 2310945485"

title = "ΛΙΑΝΙΚΗΝ ΑΠΟΔΕΙΞΗΣ ΠΩΛΗΣΗΣ"
name = "MANGO Beach Bar"
owner = "ΑΘΑΝΑΣΙΟΣ ΤΖΟΓΑΝΟΣ"
location = "Ακτή Καλογριάς"
afm = 32
doy = "ΔΟΥ ΠΟΛΥΓΥΡΙΟΥ"
thl = 3894259829
thl_p = f'ΤΗΛ {str(thl)}'.center(32)
afm_doy = f'Α.Φ.Μ. {afm} - {doy}'.center(32)


print("*"*50)
print()



print(f"{title.center(32)}\n{name.center(32)}\n{owner.center(32)}\n{location.center(32)}\n{afm_doy}\n{thl_p}")



items = ['Chips', 'Milk', 'Chocolate']
price = ['19.99', '1.56', '0.57']

print()
print()

for i in range(len(items)):
    print(f'{items[i]} {price[i]}')


print()
print("*"*50)

