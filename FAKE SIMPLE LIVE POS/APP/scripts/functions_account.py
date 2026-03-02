import json

def create_account():

    #open json accounts
    with open('json/accounts.json', 'r') as f:
        write = json.load(f)

    def is_int(x) -> bool:
        for i in x:
            if i not in '0123456789':
                continue
        else:
            return False

    #VAT
    vat = input("Το Α.Φ.Μ. της επιχείρησης: ")
    while vat == '' or is_int(vat) or len(vat) != 9:
        vat = input("Το Α.Φ.Μ. της επιχείρησης: ")
    
    if vat not in write:
        write[vat] = {}

        #business name
        name = input("Το όνομα της επιχείρησης: ")
        while name == '':
            name = input("Το όνομα της επιχείρησης: ")

        write[vat]["name"] = name


        #business manager
        manager = input("Το όνομα του ιδιοκτήτη: ")
        while manager == '':
            manager= input("Το όνομα του ιδιοκτήτη: ")

        write[vat]["manager"] = manager


        #business location
        location = input("Το όνομα της περιοχής: ")
        while location == '':
            location = input("Το όνομα της περιοχής: ")

        write[vat]["location"] = location


        #business vat location
        vat_location = input("Σε ποιά ΔΟΥ είσαι εγγεγραμένος: ")
        while vat_location == '':
            vat_location = input("Σε ποιά ΔΟΥ είσαι εγγεγραμένος: ")

        write[vat]["vat_location"] = vat_location


        #business call
        call = input("Αριθμό τηλεφώνου: ")
        while call == '' or is_int(call) or len(call) != 10:
            call = input("Αριθμό τηλεφώνου: ")

        write[vat]["call"] = call

        #save json
        with open('json/accounts.json', 'w') as f:
            json.dump(write, f, indent=4)
    else:
        print("You have already an account")