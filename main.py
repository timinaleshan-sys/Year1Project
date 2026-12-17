import customer_class as cc
import product_class as pc
import expense_class as ec
import businesscollection_class as bs
import business_utils as bu


def main():
    print("\n\nWelcome to the Business System\n")
    c = bs.BusinessCollection()
    play = True

    while play:
        bu.display_menu()
        choice = bu.get_user_choice()

        match choice:

            case "1":  # Add a customer

                customer_id = int(input("Enter customer ID: "))
                name = input("Enter customer name: ")
                email = input("Enter customer email: ")
                phone = input("Enter customer phone: ")

                new_customer = cc.Customer(
                    customer_id, name, email, phone
                )

                c.add_record(new_customer)
                print("Customer added successfully!")

            case "2":  # Add a product

                product_id = int(input("Enter product ID: "))
                product_name = input("Enter product name: ")
                price = float(input("Enter product price: "))
                stock = int(input("Enter product stock: "))

                new_product = pc.Product(
                    product_id, product_name, price, stock
                )

                c.add_record(new_product)
                print("Product added successfully!")

            case "3":  # Add an expense

                expense_id = int(input("Enter expense ID: "))
                description = input("Enter expense description: ")
                category = input("Enter expense category: ")
                amount = float(input("Enter expense amount: "))

                new_expense = ec.Expense(
                    expense_id, description, category, amount
                )

                c.add_record(new_expense)
                print("Expense added successfully!")

            case "4":  # See business collection

                c.display_records()

            case "5":  # Generate business report

                bu.generate_report(c)

            case "6":  # Process existing report

                bu.process_report()

            case "7":  # End program

                play = False

                c.write_to_file()

            case _:

                print("Invalid choice. Please choose between 1 and 7.")


if __name__ == "__main__":
    main()

