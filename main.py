from checker import check_password_strength, get_strength_label

def main():
    print("🔐 Smart Password Strength Checker\n")

    password = input("Enter your password: ")

    score, suggestions = check_password_strength(password)
    strength = get_strength_label(score)

    print("\n📊 Results:")
    print("Strength:", strength)
    print("Score:", score)

    if suggestions:
        print("\n💡 Suggestions:")
        for s in suggestions:
            print("-", s)
    else:
        print("\n✅ Great! Your password is strong.")

if __name__ == "__main__":
    main()