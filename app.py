from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# Used to connect to MongoDB. I replaced the previous pet_spaces.json from prior enhancements
client = MongoClient("mongodb://localhost:27017/")
db = client["pet_boarding"]
collection = db["boarding_state"]

# Default spaces available 
default_spaces = {
    "dogSpaces": {
        "small": 10,   # Weight < 20 lbs
        "medium": 10,  # 20 lbs <= Weight <= 50 lbs
        "large": 10,   # Weight > 50 lbs
    },
    "catSpaces": {
        "available": 12,  # No weight categories
    },
}

# Daily pricing rates 
base_rate = 30
dog_upcharge = {"small": 0, "medium": 10, "large": 20}

# Grooming rates
base_grooming_rate = 50
grooming_costs = {"small": 0, "medium": 15, "large": 30}

# Get dog size. Obtained from weight input and categorized
def get_dog_size(weight):
    if weight < 20:
        return "small"
    elif weight <= 50:
        return "medium"
    else:
        return "large"


# Loads data from MongoDB, or sets defaults if it doesn't exist
def load_data():
    data = collection.find_one({"_id": "boarding_data"})
    if data:
        return (
            data.get("dogSpaces", default_spaces["dogSpaces"].copy()),
            data.get("catSpaces", default_spaces["catSpaces"].copy()),
            data.get("pets", []),
            data.get("history", []),  # Added additional data parameter for pet history
        )
    return default_spaces["dogSpaces"].copy(), default_spaces["catSpaces"].copy(), [], []


# Saves current spaces and inputted pets to MongoDB
def save_data(dogSpaces, catSpaces, pets, history):
    collection.replace_one(
        {"_id": "boarding_data"},
        {
            "_id": "boarding_data",
            "dogSpaces": dogSpaces,
            "catSpaces": catSpaces,
            "pets": pets,
            "history": history,
        },
        upsert=True,
    )

# Gets the index of pets and pet history
@app.route("/", methods=["GET"])
def index():
    dogSpaces, catSpaces, pets, history = load_data()
    message = request.args.get("msg", "")
    query = request.args.get("search", "").strip().lower()

    indexed_pets = list(enumerate(pets))
    if query:
        indexed_pets = [(i, p) for i, p in indexed_pets if query in p["name"].lower()]

    return render_template(
        "index.html",
        dogSpaces=dogSpaces,
        catSpaces=catSpaces,
        indexed_pets=indexed_pets,
        history=history,
        search_query=query,
        message=message,
    )

# Pet checkin process to obtain pet details and POST to mongodb
@app.route("/checkin", methods=["POST"])
def checkin():
    dogSpaces, catSpaces, pets, history = load_data()

    action = request.form.get("type", "").upper()
    petName = request.form.get("name", "").strip()

    try:
        petAge = int(request.form.get("age", 0))
        stayDays = int(request.form.get("stayDays", 0))
        if not petName or petAge < 0 or stayDays <= 0:  # Error handling for invalid inputs
            raise ValueError
    except ValueError:
        return redirect(url_for("index", msg="ERROR: Please enter valid whole numbers for age and stay days."))

    if action == "DOG":  # Dog check-in process
        try:
            dogWeight = float(request.form.get("weight", 0))
            if dogWeight <= 0:  # Error handling for invalid inputs
                raise ValueError
        except ValueError:
            return redirect(url_for("index", msg="ERROR: Weight must be greater than 0."))

        size_category = get_dog_size(dogWeight)

        if dogSpaces[size_category] > 0:
            wants_grooming = request.form.get("grooming") == "Yes"
            grooming = "Yes" if wants_grooming else "No"

            daily_rate = base_rate + dog_upcharge[size_category]
            boarding_cost = daily_rate * stayDays
            grooming_fee = base_grooming_rate + grooming_costs[size_category] if wants_grooming else 0
            total_price = boarding_cost + grooming_fee

            pets.append({   # Adds the dog to mongoDB
                "name": petName,
                "type": "DOG",
                "age": petAge,
                "weight": dogWeight,
                "size": size_category,
                "stayDays": stayDays,
                "grooming": grooming,
                "totalPrice": total_price,
            })

            dogSpaces[size_category] -= 1  # Decreases available space 
            save_data(dogSpaces, catSpaces, pets, history)
            return redirect(url_for("index", msg=f"Confirmation: {petName} checked in! Total: ${total_price:.2f}"))
        else:
            return redirect(url_for("index", msg=f"Sorry, no available {size_category} spaces for dogs."))

    elif action == "CAT": # Cat check-in process
        if catSpaces["available"] > 0:
            total_price = base_rate * stayDays

            pets.append({  # Adds the cat to mongoDB
                "name": petName,
                "type": "CAT",
                "age": petAge,
                "stayDays": stayDays,
                "totalPrice": total_price,
            })

            catSpaces["available"] -= 1  # Decreases available space
            save_data(dogSpaces, catSpaces, pets, history)
            return redirect(url_for("index", msg=f"Confirmation: {petName} checked in! Total: ${total_price:.2f}"))
        else:
            return redirect(url_for("index", msg="Sorry, no available spaces for cats."))

    return redirect(url_for("index"))

# Checks out a specific pet within the database, saves it to history, and adds the space back
@app.route("/checkout/<int:pet_index>", methods=["POST"])
def checkout(pet_index):
    dogSpaces, catSpaces, pets, history = load_data()

    if 0 <= pet_index < len(pets):
        pet_to_remove = pets.pop(pet_index)
        if pet_to_remove["type"] == "DOG":
            dogSpaces[pet_to_remove["size"]] += 1
        else:
            catSpaces["available"] += 1

        history.insert(0, pet_to_remove)
        save_data(dogSpaces, catSpaces, pets, history)
        return redirect(
            url_for("index", msg=f"Checked out {pet_to_remove['name']}. Amount due: ${pet_to_remove['totalPrice']:.2f}.")
        )

    return redirect(url_for("index"))

# Resets database to default values, deleting all pets and history
@app.route("/reset", methods=["POST"])
def reset():
    dogSpaces = default_spaces["dogSpaces"].copy()
    catSpaces = default_spaces["catSpaces"].copy()
    save_data(dogSpaces, catSpaces, [], [])
    return redirect(url_for("index", msg="Database reset to 30 dog spaces, 12 cat spaces, and 0 active pets."))

# Run application
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)