


class DonationItem:
    """
    One type of donated item, its price, and how many there are.
    """

    def __init__(self, name: str, price: float, quantity: int = 0) -> None:
        """
        Sets the name, price and quantity.
        :param name: the item name, like Books
        :param price: the price for one item
        :param quantity: how many there are (0 if it is negative)
        """
        self.__name: str = name
        self.__price: float = price
        if quantity < 0:
            quantity = 0
        self.__quantity: int = quantity

    def get_name(self) -> str:
        """
        Gets the item name.
        :return: the name
        """
        return self.__name

    def get_price(self) -> float:
        """
        Gets the price of one item.
        :return: the price
        """
        return self.__price

    def get_quantity(self) -> int:
        """
        Gets how many there are.
        :return: the quantity
        """
        return self.__quantity

    def add(self, amount: int) -> None:
        """
        Adds to the quantity.
        :param amount: how many to add
        :raises ValueError: if the amount is 0 or less
        """
        if amount <= 0:
            raise ValueError
        self.__quantity += amount

    def remove(self, amount: int) -> None:
        """
        Takes away from the quantity.
        :param amount: how many to take away
        :raises ValueError: if the amount is 0 or less, or more than there are
        """
        if amount <= 0 or amount > self.__quantity:
            raise ValueError
        self.__quantity -= amount

    def get_total(self) -> float:
        """
        Gets the total (price times quantity).
        :return: the total
        """
        return self.__price * self.__quantity

    def __str__(self) -> str:
        """
        Shows the item info.
        :return: the name, quantity, price and total as text
        """
        return f'{self.__name}: {self.__quantity} x ${self.__price:.2f} = ${self.get_total():.2f}'
