# import the main window object (mw) from aqt
from aqt import mw

# import all of the Qt GUI library
from aqt.qt import QAction, qconnect

# import the "show info" tool from utils.py
from aqt.utils import showInfo

# We're going to add a menu item below. First we want to create a function to
# be called when the menu item is activated.


def cardCount() -> None:
    # get the number of cards in the current collection, which is stored in
    # the main window
    if mw.col is None:
        return
    cardCount = mw.col.card_count()
    # show a message box
    showInfo(f"Card count: {cardCount}")


# create a new menu item, "test"
action = QAction("Consistency Score", mw)
# set it to call testFunction when it's clicked
qconnect(action.triggered, cardCount)
# and add it to the tools menu
mw.form.menuTools.addAction(action)
