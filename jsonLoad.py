import json

def load_data(codebook_data):
    with open(codebook_data, "r") as file:
        data = json.load(file)
    return data

def display_users(data):
    print("Users and Their Connections:\n")
    for user in data["users"]:
        print(
            f"{user['name']} (ID: {user['id']}) - "
            f"Friends: {user['friends']} - "
            f"Liked Pages: {user['liked_pages']}"
        )

    print("\nPages:\n")
    for page in data["pages"]:
        print(f"{page['id']}: {page['name']}")

# Load and display the data
data = load_data("codebook_data.json")
display_users(data)
