# --- MODELS LAYER ---
class Pet:
    def __init__(self, pet_id, name, species, price):
        self.__pet_id = pet_id
        self.__name = name
        self.__species = species
        self.__price = price

    # Getters
    def get_pet_id(self): return self.__pet_id
    def get_name(self): return self.__name
    def get_species(self): return self.__species
    def get_price(self): return self.__price

    def display_info(self):
        print(f"ID: {self.__pet_id} | Name: {self.__name} | Species: {self.__species} | Price: ${self.__price}")

# --- SERVICES LAYER ---
class StoreService:
    def __init__(self):
        self.inventory = []
        self.revenue = 0.0

    def add_pet(self, pet):
        self.inventory.append(pet)

    def view_inventory(self):
        if not self.inventory:
            print("No pets in inventory.")
        for pet in self.inventory:
            pet.display_info()

    def sell_pet(self, pet_id):
        for pet in self.inventory:
            if pet.get_pet_id() == pet_id:
                self.revenue += pet.get_price()
                self.inventory.remove(pet)
                print(f"Sold {pet.get_name()} successfully!")
                return
        print("Pet ID not found.")

# --- VIEWS LAYER ---
def console_view():
    service = StoreService()
    while True:
        print("\n--- PET STORE MENU ---")
        print("1. Add a new pet")
        print("2. View inventory")
        print("3. Sell a pet")
        print("4. View total revenue")
        print("5. Exit")
        choice = input("Choice: ")

        if choice == '1':
            pid = input("Pet ID: ")
            name = input("Name: ")
            species = input("Species: ")
            price = float(input("Price: "))
            service.add_pet(Pet(pid, name, species, price))
        elif choice == '2':
            service.view_inventory()
        elif choice == '3':
            pid = input("Enter Pet ID to sell: ")
            service.sell_pet(pid)
        elif choice == '4':
            print(f"Total Revenue: ${service.revenue}")
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid input.")

if __name__ == "__main__":
    console_view()