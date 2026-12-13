
from PyQt6.QtWidgets import *
from gui import *
from storage import load_items, save_items


class Logic(QMainWindow, Ui_MainWindow):
    """
    Connects the buttons to the items and the csv file.
    """

    def __init__(self) -> None:
        """
        Sets up the window, loads the saved items, and connects the buttons.
        """
        super().__init__()
        self.setupUi(self)
        self.items = load_items()

        self.button_add.clicked.connect(lambda: self.add_items())
        self.button_remove.clicked.connect(lambda: self.remove_items())

        self.update_summary()

    def get_picked_index(self) -> int:
        """
        Finds which item is picked.
        :return: the number of the picked item, or -1 if none is picked
        """
        if self.radio_books.isChecked():
            return 0
        elif self.radio_short_sleeve.isChecked():
            return 1
        elif self.radio_long_sleeve.isChecked():
            return 2
        elif self.radio_hoodie.isChecked():
            return 3
        elif self.radio_name_brand_hoodie.isChecked():
            return 4
        else:
            return -1

    def add_items(self) -> None:
        """
        Adds the quantity to the picked item and saves it.
        Shows a message if no item is picked or the quantity is wrong.
        """
        index = self.get_picked_index()
        if index == -1:
            self.label_message.setText('Pick an item type first')
        else:
            item = self.items[index]
            try:
                amount = int(self.input_quantity.text().strip())
                item.add(amount)
                save_items(self.items)
                self.label_message.setText(f'Added {amount} to {item.get_name()}')
                self.input_quantity.setText('')
                self.update_summary()
            except ValueError:
                self.label_message.setText('Quantity must be a whole number above 0')

    def remove_items(self) -> None:
        """
        Takes the quantity away from the picked item and saves it.
        Shows a message if no item is picked, the quantity is wrong,
        or there are not that many to take away.
        """
        index = self.get_picked_index()
        if index == -1:
            self.label_message.setText('Pick an item type first')
        else:
            item = self.items[index]
            try:
                amount = int(self.input_quantity.text().strip())
                if amount > item.get_quantity():
                    self.label_message.setText(f'There are only {item.get_quantity()} {item.get_name()} to remove')
                else:
                    item.remove(amount)
                    save_items(self.items)
                    self.label_message.setText(f'Removed {amount} from {item.get_name()}')
                    self.input_quantity.setText('')
                    self.update_summary()
            except ValueError:
                self.label_message.setText('Quantity must be a whole number above 0')

    def update_summary(self) -> None:
        """
        Shows the count and total for each item, plus the overall totals.
        """
        names = ''
        counts = ''
        totals = ''
        total_items = 0
        total_value = 0.0
        for item in self.items:
            names += f'{item.get_name()} (${item.get_price():.2f})\n'
            counts += f'{item.get_quantity()}\n'
            totals += f'${item.get_total():.2f}\n'
            total_items += item.get_quantity()
            total_value += item.get_total()
        names += '\nTOTAL'
        counts += f'\n{total_items}'
        totals += f'\n${total_value:.2f}'
        self.label_names.setText(names)
        self.label_counts.setText(counts)
        self.label_totals.setText(totals)
