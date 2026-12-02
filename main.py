
from trainer import start_training


def main():

    while True:
        print("==============================")
        print("         PYTRAINER")
        print("==============================")
        print("Welcome to your Python learning app!")

        print("\n1. Start Training")
        print("2. View Results History")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            start_training()

        elif choice == "2":
            print("Results history is not connected yet.")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


main()
