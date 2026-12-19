raw_users = [
    {"user_id": " u101 ", "name": "  rahul sharma ", "age": "28", "email": "rahul@gmail.com"},
    {"user_id": "u102", "name": "Sneha Reddy", "age": "twenty", "email": "sneha@yahoo.com"},
    {"user_id": "u103", "name": "", "age": 35, "email": "vikram@outlook.com"},
    {"user_id": "u104", "name": "  divya nair", "age": "17", "email": "divya@gmail.com"},
    {"user_id": "u105", "age": 42, "email": "missing_name@gmail.com"}
]

def validate_and_clean_user(user):
    try:
        user_id = user["user_id"].strip().upper()
        name = user["name"].strip().title()
        age = int(user["age"])
        email = user["email"].strip().lower()

        if name == "":
            return None
        if age < 18:
            return None
        
        return {
            "user_id": user_id,
            "name": name,
            "age": age,
            "email": email
        }
    except (KeyError, ValueError, TypeError):
        return None


valid_users = []
rejected_count = 0
for user in raw_users:
    cleaned_users = validate_and_clean_user(user)
    if cleaned_users is not None:
        valid_users.append(cleaned_users)
    else:
        rejected_count += 1
print(f"Valid Users : {valid_users}")
print(f"Total Rejected Records : {rejected_count}")