
from logic import *


def main() -> None:
    """
    Opens the Goodwill Donation Tracker window.
    """
    application = QApplication([])
    window = Logic()
    window.setWindowTitle('Goodwill Donation Tracker')
    window.setFixedSize(470, 455)
    window.show()
    application.exec()


if __name__ == '__main__':
    main()
