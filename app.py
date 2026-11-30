import json
import os

# JSON database for available spaces
database = "pet_spaces.json"

# Default space capacities with breakdown by dog weight/size
default_spaces = {
    "dogSpaces": {
        "small": 10, # Weight < 20 lbs
        "medium": 10, # 20 lbs < Weight < 50 lbs
        "large": 10, # Weight > 50 lbs
    },
    "catSpaces": {
        "available": 12,}, # No weight categories
}

# Daily pricing rates. Base rate increased depending on dog size
base_rate = 30
dog_upcharge = {
    "small": 0,
    "medium": 10,
    "large": 20,
}

# Flat grooming pricing rates (Dogs only)
base_grooming_rate = 50
grooming_costs = {
    "small": 0,
    "medium": 15,
    "large": 30,
}

# Determines dog size based on weight input during check-in
def get_dog_size(weight):
  if weight < 20:
    return "small"
  elif weight <= 50:
    return "medium"
  else:
    return "large"
  

# Loads saved space counts from a file, or sets defaults if none exist. Added functionality to load checked-in pet information
def load_data():
  if os.path.exists(database):
    with open(database) as file:
      data = json.load(file)
      dog_spaces = data.get("dogSpaces", default_spaces["dogSpaces"].copy())
      cat_spaces = data.get("catSpaces", default_spaces["catSpaces"].copy())
      pets = data.get("pets", [])
      return dog_spaces, cat_spaces, pets

  return default_spaces["dogSpaces"].copy(), default_spaces["catSpaces"].copy(), []

# Saves the current space counts to pet_spaces.json. Added active pet list
def save_data(dogSpaces, catSpaces, pets):
  with open(database, "w") as file:
    json.dump(
        {"dogSpaces": dogSpaces, "catSpaces": catSpaces, "pets": pets},
        file,
        indent=2,
    )

# Search function for checked-in pets
def search_pets(pets):
  if not pets: # Error Handling for no pets
    print("\nNo pets are currently checked in.")
    return
  
  # Allows user to pull all pets, or just the matching name from input
  query = input("Enter pet name to search (or press Enter to view all): ").strip().lower()
  matches = [p for p in pets if query in p["name"].lower()]

  if not matches:   # Error handling for typos or mismatched names
    print(f"\nNo checked-in pets found matching '{query}'.")
    return

  print(f"\n--- Found {len(matches)} Pet(s) ---")    # Returns search parameter.
  for pet in matches:
    if pet["type"] == "DOG": # Splits return between dog and cat since dogs have more information to return
      print(
          f"• {pet['name']} (Dog - {pet['size'].capitalize()}, {pet['weight']:g} lbs) | "
          f"Age: {pet['age']} | Stay: {pet['stayDays']} days | "
          f"Grooming: {pet['grooming']} | Total: ${pet['totalPrice']:.2f}"
      )
    else:
      print(
          f"• {pet['name']} (Cat) | Age: {pet['age']} | "
          f"Stay: {pet['stayDays']} days | Total: ${pet['totalPrice']:.2f}"
      )

# Checkout function 
def check_out_pet(dogSpaces, catSpaces, pets):
  if not pets:   # Error handling for empty database
    print("\nNo pets are currently checked in to check out.")
    return

  name = input("Enter the name of the pet to check out: ").strip().lower() # Checkout input
  matches = [p for p in pets if p["name"].lower() == name]

  if not matches:
    print(f"\nERROR: No pet named '{name}' is currently checked in.")  # Error handling for typo or mismatched name
    return

  # Error handling for multiple pets with the same name. 
  if len(matches) > 1:
    print(f"\nMultiple pets found named '{matches[0]['name']}':")
    for idx, p in enumerate(matches, 1):
      details = f"{p['type']} - {p['size']}" if p["type"] == "DOG" else "CAT"
      print(f"{idx}. {p['name']} ({details}, Age: {p['age']}, Stay: {p['stayDays']} days)")
    
    while True:
      choice = input("Enter the number of the pet to check out: ").strip()  # Allows user to input the number matching which pet to checkout
      if choice.isdigit() and 1 <= int(choice) <= len(matches): # Error handling for invalid input
        pet_to_remove = matches[int(choice) - 1]
        break
      print("ERROR: Invalid selection.")  
  else:
    pet_to_remove = matches[0]

  # Removes pet from input and increases space available
  pets.remove(pet_to_remove)
  if pet_to_remove["type"] == "DOG":
    dogSpaces[pet_to_remove["size"]] += 1
  else:
    catSpaces["available"] += 1

  save_data(dogSpaces, catSpaces, pets)
  print(  # Checkout confirmation
      f"\nChecked out {pet_to_remove['name']} ({pet_to_remove['type']}). "
      f"Amount due: ${pet_to_remove['totalPrice']:.2f}. Space is now available!"
  )

# Main terminal function
def pet_boarding_system():
  dogSpaces, catSpaces, pets = load_data()  

  while True:  # While loop for terminal access. Added breakdown for dog sizes
    print(
        f"\nWelcome! Available spaces — Dogs: Small ({dogSpaces['small']}), "
        f"Medium ({dogSpaces['medium']}), Large ({dogSpaces['large']}) | "
        f"Cats: {catSpaces['available']}"
    )

    action = ( # Initial user input menu
        input("Enter 'DOG' or 'CAT' to check in, 'SEARCH', 'CHECKOUT', 'RESET', or 'QUIT': ")  
        .strip()
        .upper()
    )

    if action == "QUIT": # Quit function. Exits terminal
      print("Thank you for using the Pet Boarding Application. Data saved. Bye!")
      break

    if action == "RESET":  # Resets database to default spaces and removes all pet data
      dogSpaces = default_spaces["dogSpaces"].copy()
      catSpaces = default_spaces["catSpaces"].copy()
      pets = []
      save_data(dogSpaces, catSpaces, pets)
      print("Database reset to 30 dog spaces, 12 cat spaces, and 0 active pets.")
      continue

    if action == "SEARCH":  # Routes user to search function
      search_pets(pets)
      continue

    if action == "CHECKOUT": #  Routes user to checkout function
      check_out_pet(dogSpaces, catSpaces, pets)
      continue

    if action not in ["DOG", "CAT"]: # Error handling for invalid input
      print("\nERROR: Invalid option. Please enter DOG, CAT, SEARCH, CHECKOUT, RESET, or QUIT.")
      continue

    # Gather pet details
    petName = input("Enter pet name: ").strip()
    
    # Error handling for invalid entry. Must be integer
    while True:
      petAge = input(f"How old is {petName}? (years): ").strip()
      if petAge.isdigit():
        petAge = int(petAge)
        break
      print("ERROR: Please enter a whole number.")
      
    # Error handling for invalid length of stay. Must be integer
    while True:
      stayDays = input(f"How long is {petName} staying? (days): ").strip()
      if stayDays.isdigit() and int(stayDays) > 0:
        stayDays = int(stayDays)
        break
      print("ERROR: Please enter a whole number.")

    # Dog check-in process
    if action == "DOG":
      while True:
        weight_input = input(f"How much does {petName} weigh? (lbs): ").strip()  # Gather dog weight from input to determine size category
        try:
          dogWeight = float(weight_input)
          if dogWeight > 0:  # Error handling for invalid weight
            break
          print("ERROR: Weight must be greater than 0.")
        except ValueError:  # Error handling for invalid weight
          print("ERROR: Please enter a valid number for weight.")

      size_category = get_dog_size(dogWeight)

      # Checks for available space, then obtain grooming input
      if dogSpaces[size_category] > 0:
        grooming_input = input("Do you want grooming? (Yes/No): ").strip().upper()
        wants_grooming = grooming_input in ["YES", "Y"]
        grooming = "Yes" if wants_grooming else "No"

        daily_rate = base_rate + dog_upcharge[size_category]
        boarding_cost = daily_rate * stayDays
        grooming_fee = (  # Determines grooming cost
            base_grooming_rate + grooming_costs[size_category]
            if wants_grooming
            else 0
        )
        total_price = boarding_cost + grooming_fee  # Adds grooming to total cost

        # Saves dog to database
        pets.append({
            "name": petName,
            "type": "DOG",
            "age": petAge,
            "weight": dogWeight,
            "size": size_category,
            "stayDays": stayDays,
            "grooming": grooming,
            "totalPrice": total_price,
        })

        dogSpaces[size_category] -= 1  # Decrements available space matching the dog's size
        save_data(dogSpaces, catSpaces, pets)  # Save updated count 

        # Confirmation for dog check in
        print(
            f"\nConfirmation: {petName} ({size_category.capitalize()} dog, "
            f"{dogWeight:g} lbs) has been checked in for {stayDays} days "
            f"(Grooming: {grooming})."
        )
        print(
            f"Boarding: ${daily_rate}/day (${boarding_cost:.2f}) | "
            f"Grooming: ${grooming_fee:.2f} | Total Price: ${total_price:.2f}"
        )
      else:
        print(f"Sorry, there are no available {size_category} spaces for dogs.")

    # Cat check-in process
    elif action == "CAT":
      if catSpaces["available"] > 0:
        daily_rate = base_rate
        total_price = daily_rate * stayDays

        # Save cat to database
        pets.append({
            "name": petName,
            "type": "CAT",
            "age": petAge,
            "stayDays": stayDays,
            "totalPrice": total_price,
        })

        catSpaces["available"] -= 1  # Decrement spaces
        save_data(dogSpaces, catSpaces, pets) # Save updated count

        # Confirmation for cat check in
        print(f"\nConfirmation: {petName} has been checked in for {stayDays} days.")
        print(f"Boarding: ${daily_rate}/day | Total Price: ${total_price:.2f}")
      else:
        print("Sorry, there are no available spaces for cats.")

# Check if script is running then execute check in function. Added for importing purposes in future enhancements
if __name__ == "__main__":
  pet_boarding_system()