import json
import os

# JSON database for available spaces
database = "pet_spaces.json"

# Loads saved space counts from a file, or sets defaults if none exist.
def load_spaces():
  
  if os.path.exists(database):
    with open(database) as file: # Open database in read/default mode
      data = json.load(file)
      return data.get("dogSpaces", 30), data.get("catSpaces", 12)
  return 30, 12

# Saves the current space counts to pet_spaces.json
def save_spaces(dogSpaces, catSpaces):

  with open(database, "w") as file:  # Open database in write mode
    json.dump({"dogSpaces": dogSpaces, "catSpaces": catSpaces}, file)


def pet_check_in():
  # Load previously saved spaces instead of resetting upon terminal exit
  dogSpaces, catSpaces = load_spaces()

  # While loop for terminal access  
  while True:
    print(f"\nWelcome! There are currently {dogSpaces} dog spaces & {catSpaces} cat spaces available.")

    # Get pet type, reset database, or quit terminal.
    petType = (
        input("Enter pet type (DOG/CAT), 'RESET', or 'QUIT': ").strip().upper()  # Force upper-case on input
    )
    
    # Quit function to exit
    if petType == "QUIT":
      print("Thank you for using the Pet Boarding Application. Available spaces remaining saved to database. Bye!")
      break

    # Reset database with 30 dog spaces and 12 cat spaces. 
    if petType == "RESET":
      dogSpaces, catSpaces = 30, 12
      save_spaces(dogSpaces, catSpaces)
      print("Spaces have been reset to 30 dog spaces and 12 cat spaces.")
      continue

    # Error handle for invalid pet type input
    if petType not in ["DOG", "CAT"]:
      print(f"\nERROR: Invalid pet type. Please enter DOG or CAT.")
      continue

    # Gather pet details and length of stay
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
    if petType == "DOG":
      if dogSpaces > 0:
          
        # Grooming function applicable to dog only
        grooming_input = (
            input("Do you want grooming? (Yes/No): ").strip().upper()
        )
        grooming = "Yes" if grooming_input in ["YES", "Y"] else "No"
        
        # Confirmation for dog check in
        print(f"{petName} has been checked in for {stayDays} days (Grooming: {grooming}).")
        dogSpaces -= 1 # Decrement spaces
        save_spaces(dogSpaces, catSpaces)  # Save updated count immediately
      else:
        print("Sorry, there are no available spaces for dogs.")

    # Cat check-in process
    elif petType == "CAT":
      if catSpaces > 0:
        
        # Confirmation for cat check in
        print(f"{petName} has been checked in for {stayDays} days.")
        catSpaces -= 1  # Decrement spaces
        save_spaces(dogSpaces, catSpaces)  # Save updated count immediately
      else:
        print("Sorry, there are no available spaces for cats.")

# Check if script is running then execute check in function. Added for importing purposes in future enhancements
if __name__ == "__main__":
  pet_check_in()