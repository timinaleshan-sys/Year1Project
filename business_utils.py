def display_menu():
    
    print("\n*** BUSINESS MANAGEMENT MENU ***")
    print("1. Add a customer")
    print("2. Add a product")
    print("3. Add an expense")
    print("4. View business collection")
    print("5. Generate business report")
    print("6. Process an existing report")
    print("7. End program")

def get_user_choice():
    choice = input("Please choose 1, 2, 3, 4, 5, 6 or 7:\n")
    return choice

def process_report():
    fname = input("Enter report file name:\n")

    try:
        with open(fname, "r") as f:
            lines = f.readlines()

        print("\nbusiness report:\n")

        for line in lines:
            print(line, end="")

    except FileNotFoundError:
        print("No such file")
       


def generate_report(collection):
    print("\nbusiness report is being generated...\n")

    with open("business_report.txt", "w") as f:
        for item in collection.records:
            f.write(str(item) + "\n")

    print("Business report saved successfully.")
