from pathlib import Path
from tabulate import tabulate
import random


# ======== Shoe class ==========
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        '''
        Initialise Class
        Attributes:
            country
            code
            product
            cost
            quantity
        '''
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        '''
        Returns the cost of the shoe.
        '''
        return self.cost

    def get_quantity(self):
        '''
        Returns the quantity of the shoes.
        '''
        return self.quantity

    def __str__(self):
        '''
        Returns a string representation of the class.
        '''
        string = "-------------------\n"\
            f"{self.code} - {self.product}" \
            f"\nCountry: {self.country}, Cost: {self.cost}, " \
            f"Quantity: {self.quantity}"\
            "\n-------------------"
        # Return centred string
        return "\n".join(line.center(55) for line in string.splitlines())


# ========== Variables ==========

# This list will be used to store a list of objects of shoes.
shoe_list = []

# Get path of inventory.txt based on this file's directory.
# inventory.py and inventory.txt need to be saved in the same location.
base = Path(__file__).parent  # Get directory of current file
file_path = base / "inventory.txt"

# Boolean to check if file inventory.txt is already loaded
file_loaded = False


# ========== Functions ==========
def read_shoes_data():
    '''
    Opens the file inventory.txt and reads the data from this file.
    Inventory.txt must be saved in same location as this file (inventory.py).
    Creates a shoe object with each line of data and appends this object
    to the shoe list.
    '''
    # Try/except to handle file not found error.
    try:
        with open(file_path, 'r') as file:
            shoe_data = file.readlines()
            print("File 'inventory.txt' read successfully".center(55))

            # Check file isn't empty
            if len(shoe_data) > 1:

                shoe_data.pop(0)  # Remove first line as it is a header line

                shoe_count = 0
                # List of shoe codes within shoe list
                shoe_codes = [shoe.code for shoe in shoe_list]

                for shoe in shoe_data:
                    shoe_item = shoe.strip().split(",")
                    try:
                        # Only add shoe if it isn't already within shoe list
                        if shoe_item[1] not in shoe_codes:
                            try:
                                # Add each shoe as a shoe object
                                # to the shoe list
                                shoe_list.append(Shoe(shoe_item[0],
                                                      shoe_item[1],
                                                      shoe_item[2],
                                                      int(shoe_item[3]),
                                                      int(shoe_item[4])))
                                shoe_count += 1
                            # Exception handling if values aren't integers
                            except ValueError as error:
                                print()
                                print(font_reg(f"Error - {shoe_item[2]}: "),
                                      error)
                                print(font_reg("Skipped shoe"))

                    # Error handling if line is incomplete
                    except IndexError as error:
                        print()
                        print(font_reg("Error: "), error)
                        print(font_reg("Skipped shoe - incomplete data"))

                global file_loaded
                file_loaded = True
                print()

                # Show number of shoes added
                if shoe_count == 0:
                    print("No shoes added".center(55))
                elif shoe_count == 1:
                    print("1 shoe added".center(55))
                else:
                    print(f"{shoe_count} shoes added".center(55))

            else:
                print("- File is empty -".center(55))

    except FileNotFoundError:
        print("File 'inventory.txt' not found".center(55))
        print("Please ensure 'inventory.txt' is "
              "saved in the same folder".center(55))
        print("as 'inventory.py'".center(55))


def capture_shoes(country, code, product, cost, quantity):
    '''
    Captures data about a shoe and appends this object to the shoe list and
    'inventory.txt' file.
    If the file doesn't exist the function creates it.

    Parameters:
        Shoe data:
            - country
            - code
            - product
            - cost
            - quantity
    '''
    # Check if inventory.txt exists
    if file_path.exists():
        # Append shoe to inventory.txt file
        with open(file_path, 'a') as file:
            file.write(f"\n{country},{code},{product},{cost},{quantity}")

    # If file doesn't, create the file
    else:
        # Write shoe to inventory.txt file
        with open(file_path, 'w') as file:
            file.write("Country,Code,Product,Cost,Quantity\n"
                       f"{country},{code},{product},{cost},{quantity}")

            print("\n"
                  + font_reg("- Created file 'inventory.txt' -".center(55)))

    # Add shoe object to shoe list
    shoe_list.append(Shoe(country, code, product, cost, quantity))

    print("\n" + str(shoe_list[-1]) + "\n")
    print("Shoe added".center(55))


def view_all():
    '''
    Prints the details of the shoes within the shoe list as a table using
    tabulate.
    '''
    # Title
    print("List of Shoes Currently Loaded".center(55) + "\n")

    # Check shoe list isn't empty
    if shoe_list:
        headers = ["Country", "Code", "Product", "Cost", "Quantity"]
        table_data = [[shoe.country, shoe.code, shoe.product, shoe.cost,
                       shoe.quantity] for shoe in shoe_list]

        # Print data as a grid using tabulate
        print(tabulate(table_data, headers, tablefmt="orgtbl"))

    else:
        print("No shoe data available to show".center(50))
        print("Please select read data from the main menu,")
        print("or add data using capture shoe")


def re_stock():
    '''
    Finds the shoe object with the lowest quantity.
    Asks the user how much they want to increase the stock by
    and then updates the quantity.
    '''
    # Find lowest stocked item
    shoe_quantities = [shoe.get_quantity() for shoe in shoe_list]
    restock_item = shoe_quantities.index(min(shoe_quantities))
    print("Lowest stocked item".center(55) + "\n")
    print(shoe_list[restock_item], "\n\n")

    input_message = "How much would you like to increase stock by?: "
    # Ask user to input how much to increase stock by
    while True:
        restock_amount = input(input_message.center(55))
        if restock_amount.isdigit():
            restock_amount = int(restock_amount)
            break
        else:
            input_message = "Please enter value as digits: "

    # Update value within shoe list
    shoe_list[restock_item].quantity += restock_amount

    # Update inventory.txt file
    with open(file_path, 'w') as file:
        temp = "Country,Code,Product,Cost,Quantity\n"  # Header row
        for shoe in shoe_list:
            temp += f"{shoe.country},{shoe.code},{shoe.product},"\
                f"{shoe.cost},{shoe.quantity}\n"

        file.write(temp)

    # Update user with new quantity
    print("\n" + f"Quantity updated to {shoe_list[restock_item].quantity}"
          .center(55))


def search_shoe(shoe_code):
    '''
    Searches for a shoe from the list using the shoe code.
    Returns the shoe object, or None if not found.
    '''
    # Linear search for shoe object
    for shoe in shoe_list:
        if shoe.code == shoe_code:
            return shoe
    # If not found, return None
    return None


def value_per_item():
    '''
    Calculates the total value for each item.
    Prints this information as a table using tabulate.
    '''
    # Title
    print("Total Value of Each Shoe".center(55) + "\n")

    headers = ["Code", "Product", "Cost", "Quantity", "Total Value"]
    table_data = [[shoe.code, shoe.product, shoe.cost, shoe.quantity,
                   shoe.get_cost()*shoe.get_quantity()] for shoe in shoe_list]

    # Print data as a grid using tabulate
    print(tabulate(table_data, headers, tablefmt="orgtbl"))


def highest_qty():
    '''
    Determines the product with the highest quantity and
    prints this shoe as being for sale.
    '''
    # Find highest stocked item
    shoe_quantities = [shoe.get_quantity() for shoe in shoe_list]
    item = shoe_quantities.index(max(shoe_quantities))
    print("Highest stocked item for sale".center(55) + "\n")
    print(shoe_list[item])


def font_reg(text):
    '''
    Removes bold formatting from text

    Parameters:
        text (str): Text to remove bold formatting from

    Returns:
        Formatted text
    '''
    return f"\033[0m{text}\033[1m"


# ========== Title Message ==========

print("\033[1m")  # Make text bold
print("__________________________________________________________".center(55))
print()
print("\n" + "WAREHOUSE STOCK".center(55) + "\n")
print("__________________________________________________________".center(55))
print()

# ========== Main Menu ==========

while True:

    print("\n\n" + "================== Main Menu ==================".center(55)
          + "\n")

    # Shoe extra message if file has already been loaded
    if file_loaded:
        print("1: Read shoe data ", font_reg("- already loaded"))
    else:
        print("1: Read shoe data")
    print("2: Capture shoes")

    # These options require loaded data, so only show if it has been loaded
    if len(shoe_list) > 0:
        print("3: View all")
        print("4: Restock")
        print("5: Search shoe")
        print("6: Value per item")
        print("7: Highest quantity")
        menu_len = 7
    else:
        print("\n"+font_reg("- Please add shoe data to view more options -"
                            .center(55)))
        menu_len = 2

    print("\n")

    input_message = "Please select a menu option, or type 'exit' to close "\
                    "the program: "

    # Ask user for menu option
    while True:

        user_input = input(input_message).lower()

        # Exit the program
        if user_input == "exit":
            break
        # Check number is a menu option
        elif user_input.isdigit():

            user_input = int(user_input)

            if user_input > 0 and user_input <= menu_len:
                break
            else:
                input_message = "Please enter a valid menu option: "
        # Invalid input
        else:
            input_message = "Please enter the menu number using digits: "

# ========== Menu Handling ==========

    print("\n")
    print("===============================================".center(55) + "\n")

    # 1: Read shoe data
    if user_input == 1:
        read_shoes_data()

    # 2: Capture shoes
    elif user_input == 2:
        # Ask user for shoe data
        cptr_input = []
        cptr_input.append(input("Country: ").capitalize())
        cptr_input.append(input("Product Code: ").upper())
        cptr_input.append(input("Product Name: ").capitalize())
        while True:
            try:
                cptr_input.append(int(input("Cost: ")))
                break
            except ValueError:
                print(font_reg("- Expected Numerical Value -"))
        while True:
            try:
                cptr_input.append(int(input("Quantity: ")))
                break
            except ValueError:
                print(font_reg("- Expected Numerical Value -"))

        # Ask user if they would like to add the shoe
        msg = "Would you like to add this shoe (Yes/No): "
        print()
        while True:

            inpt = input(msg.center(55)).lower()

            if inpt == "yes":
                print()
                capture_shoes(cptr_input[0], cptr_input[1], cptr_input[2],
                              cptr_input[3], cptr_input[4])
                break
            elif inpt == "no":
                break
            else:
                msg = "Invalid entry: "

    # 3: View all
    elif user_input == 3:
        view_all()

    # 4: Restock
    elif user_input == 4:
        re_stock()

    # 5: Search shoe
    elif user_input == 5:

        user_input = input("Please enter the shoe code: ".center(55)).upper()
        print()

        shoe = search_shoe(user_input)

        if shoe is not None:
            print(shoe)
        else:
            print(f"Shoe {user_input} not found".center(55))

    # 6: Value per item
    elif user_input == 6:
        value_per_item()

    # 7: Highest quantity
    elif user_input == 7:
        highest_qty()

    # user_input == Exit
    else:

        exit_message = [
            "Goodbye",
            "Thank you for stopping by",
            "Have a good rest of your day",
            "See you next time"
        ]

        # Print random goodbye message
        print(exit_message[random.randrange(4)].center(55) + "\n")
        print("______________________________________________________"
              .center(55) + "\n")

        break

    print()
    print("===============================================".center(55) + "\n")
    input("Press enter to continue".center(55) + "\n")
