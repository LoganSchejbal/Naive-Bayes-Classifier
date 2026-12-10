#Simple CLI element for choices from a list that a user must select
#Logan Schejbal

#Essentially a list box with numbers to select a given element in a list
class ListSelection:
    #initialization method
    #list [Object] objects that you want a user to select from 
    def __init__(self, list):
        #prints all options
        itemNum = 1
        for item in list:
            print(f'{itemNum}.) {item.getName()}')
            itemNum += 1
        #requests and tests input
        selection = input("> ")
        try:
            self.selection = list[int(selection) - 1]
        except:
            self.selection = None

    #Returns a user's selection of Object
    def getSelection(self):
        return self.selection