def check_age(age):
    if age >= 18:
        return "You are an adult."
    else:
        return "You are not an adult."

def main():
    try:
        age = int(input("Enter your age: "))
        if age < 0:
            print("Age cannot be negative.")
        else:
            print(check_age(age))
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
