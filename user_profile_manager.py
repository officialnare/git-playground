# Function to calculate total height
def calculate_total_height(users):
    total = 0

    for user in users:
        total += user["height"]

    return total


# List to store users
users = []

# Loop to capture 2 users
for i in range(2):

    print("Enter information for user", i + 1)

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    height = float(input("Enter height in cm: "))

    # Dictionary for one user
    user = {
        "name": name,
        "age": age,
        "height": height
    }

    users.append(user)

# Display user information
print("\nUser Information:")

for user in users:
    print(user["name"], "is", user["age"], "years old and", user["height"], "cm tall.")

# Calculate total height
total_height = calculate_total_height(users)

print("\nTotal combined height is:", total_height, "cm")