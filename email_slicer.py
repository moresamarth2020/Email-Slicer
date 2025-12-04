def email_slicer():
    print("\n----- Email Slicer -----")
    email = input("Enter your email address: ")

    if "@" not in email or "." not in email:
        print("❌ Invalid email format!")
        return

    username = email.split("@")[0]
    domain_full = email.split("@")[1]

    if "." not in domain_full:
        print("❌ Invalid domain format!")
        return

    domain = domain_full.split(".")[0]
    extension = domain_full.split(".")[1]

    print("\n----- Result -----")
    print(f"Username: {username}")
    print(f"Domain: {domain}")
    print(f"Extension: {extension}")

email_slicer()
