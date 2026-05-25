import os
import csv

file = "telefonbok.csv" 

def load_data():
    data = {}
    if os.path.exists(file):
        with open (file, mode='r', newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) == 2:
                    name, number = row
                    data[name] = number
    return data

def save_data(data):
    with open(file, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for name, number in data.items():
            writer.writerow([name, number]) 

def add_kontakt(data):
    name = input("Ange namn: ")
    number = input("Ange telefonnummer: ")
    data[name] = number
    print(f"{name} har lagts till i telefonboken.")

def search_kontakt(data):
    search = input("Skriv namn eller första bokstav: ").lower()

    matches = []

    for name in data:
        if name.lower().startswith(search):
            matches.append(name)

    if matches:
        print("\nFörslag:")
        for i, name in enumerate(matches, start=1):
            print(f"{i}. {name}")

        choice = input("\nVälj namnnummer eller tryck Enter för att avbryta: ")

        if choice.isdigit():
            index = int(choice) - 1

            if 0 <= index < len(matches):
                selected_name = matches[index]
                print(f"{selected_name}: {data[selected_name]}")
    else:
        print("Ingen kontakt hittades.")

def show_all_kontakter(data):
    if data:
        print("Telefonbok:")
        for name, number in data.items():
            print(f"{name}: {number}")
    else:
        print("Telefonboken är tom.")

def update_kontakt(data):
    name = input("Ange namn att uppdatera: ")
    if name in data:
        number = input("Ange nytt telefonnummer: ")
        data[name] = number
        print(f"{name} har uppdaterats.")
    else:
        print(f"{name} hittades inte i telefonboken.")

def delete_kontakt(data):
    search = input("Skriv namn eller första bokstav: ").lower()

    matches = []

    for name in data:
        if name.lower().startswith(search):
            matches.append(name)

    if matches:
        print("\nFörslag:")
        for i, name in enumerate(matches, start=1):
            print(f"{i}. {name}")

        choice = input("\nVälj nummer på kontakten att ta bort: ")

        if choice.isdigit():
            index = int(choice) - 1

            if 0 <= index < len(matches):
                selected_name = matches[index]

                del data[selected_name]

                print(f"{selected_name} har tagits bort från telefonboken.")
            else:
                print("Ogiltigt nummer.")
        else:
            print("Du måste skriva ett nummer.")
    else:
        print("Ingen kontakt hittades.")

def main():
    data = load_data()
    while True:
        print("\nTelefonbok - Välj ett alternativ:")
        print("1. Lägg till kontakt")
        print("2. Sök kontakt")
        print("3. Visa alla kontakter")
        print("4. Uppdatera kontakt")
        print("5. Ta bort kontakt")
        print("6. Avsluta")
        
        choice = input("Ange ditt val: ")
        
        if choice == '1':
            add_kontakt(data)
            save_data(data)
        elif choice == '2':
            search_kontakt(data)
        elif choice == '3':
            show_all_kontakter(data)
        elif choice == '4':
            update_kontakt(data)
            save_data(data)
        elif choice == '5':
            delete_kontakt(data)
            save_data(data)
        elif choice == '6':
            print("Avslutar programmet.")
            break
        else:
            print("Ogiltigt val, försök igen.")

if __name__ == "__main__":
    main()
 