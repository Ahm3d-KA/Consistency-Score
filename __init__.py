# import the main window object (mw) from aqt
from aqt import gui_hooks
from aqt import mw

# import all of the Qt GUI library
from aqt.qt import *

# import the "show info" tool from utils.py
from aqt.utils import qconnect, showInfo

config = mw.addonManager.getConfig(__name__)
print("var is", config["myvar"])
# We're going to add a menu item below. First we want to create a function to
# be called when the menu item is activated.


def testFunction() -> None:
    # get the number of cards in the current collection, which is stored in
    # the main window
    cardCount = mw.col.card_count()
    # show a message box
    showInfo("Card count: %d" % cardCount)


# create a new menu item, "test"
action = QAction("test", mw)
# set it to call testFunction when it's clicked
qconnect(action.triggered, testFunction)
# and add it to the tools menu
mw.form.menuTools.addAction(action)


def myfunc(card):
    print("question shown, card question is:", card.q())


gui_hooks.reviewer_did_show_question.append(myfunc)
