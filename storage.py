
import csv
from donation_item import DonationItem

FILE_NAME = 'donations.csv'
ITEM_NAMES = ['Books', 'Short Sleeve Shirts', 'Long Sleeve Shirts', 'Hoodies', 'Name Brand Hoodies']
ITEM_PRICES = [1.99, 3.99, 5.99, 5.99, 7.99]


def load_items() -> list:
    """
    Makes the list of items and loads the saved amounts from the csv file.
    If there is no file, everything starts at 0.
    :return: the list of items
    """
    quantities = [0, 0, 0, 0, 0]
    try:
        with open(FILE_NAME, 'r') as input_file:
            csv_reader = csv.reader(input_file)
            for line in csv_reader:
                try:
                    for i in range(len(ITEM_NAMES)):
                        if line[0] == ITEM_NAMES[i]:
                            quantities[i] = int(line[2])
                except ValueError:
                    pass  # the quantity is not a number
                except IndexError:
                    pass  # the line is missing a value
    except FileNotFoundError:
        pass  # no file yet, so everything starts at 0

    items = []
    for i in range(len(ITEM_NAMES)):
        items.append(DonationItem(ITEM_NAMES[i], ITEM_PRICES[i], quantities[i]))
    return items


def save_items(items: list) -> None:
    """
    Saves every item to the csv file.
    :param items: the list of items
    """
    with open(FILE_NAME, 'w', newline='') as output_file:
        csv_writer = csv.writer(output_file)
        csv_writer.writerow(['Item', 'Price', 'Quantity', 'Total'])
        for item in items:
            csv_writer.writerow([item.get_name(), f'{item.get_price():.2f}', item.get_quantity(),
                                 f'{item.get_total():.2f}'])
