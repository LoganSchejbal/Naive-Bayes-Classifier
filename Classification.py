#Class for the storage of categories
#Logan Schejbal

from copy import deepcopy

from Attribute import Attribute
from UnknownAttributeException import UnknownAttributeException

#Console Colors
COLOR_BLUE = '\033[34m'
COLOR_RESET = '\033[0m'

#Object that holds categories and represents the data for a single classification
class Classification(Attribute):
    #Initialization method
    #name string class label
    #dataLayout DataLayout pulls components from this object and deep copies them
    def __init__(self, name, dataLayout):
        super().__init__(name)
        self.categories = deepcopy(dataLayout.getCategories())
        self.priorProb = 0.0
    
    #Increases all selected atributes in each category by 1
    #attributeList list[string] specifies what attribute to increase in the same order as the categories
    def addAttributeOccurrences(self, attributeList):
        super().addOccurrence()
        for i, attribute in enumerate(attributeList):
            try:
                self.categories[i].addOccurrence(attribute)
            except UnknownAttributeException:
                print(f'''Error: Unknown Attribute "{attribute}" in column {i}''')
                
    #Calculates the prior probability and triggers the calculation of the conditional probabilities of each attribute in the categories
    #total int denotes the amount of data across all classificiation
    def calculateProb(self, total):
        if total == 0:
            return
        self.priorProb = self.occurrence / total
        for category in self.categories:
            category.calculateProb(self.occurrence)
    
    #Calculates the probability of the class given a query
    #query list[string] all attributes to consider in the probability calculation
    def runQuery(self, query):
        classProb = self.priorProb
        index = 0
        for category in self.categories:
            attribute = category.findAttribute(query[index])
            if attribute == None:
                print(f"Unknown Attribute {query[index]} in Category: {category.getName}")
                return 0
            classProb *= attribute.getCondProb()
            index += 1
        return classProb
        
    #prints itself and triggers all children to do the same
    def print(self):
        print("=" * 25)
        print(f"{COLOR_BLUE}{self.name}:{COLOR_RESET} {self.occurrence} | P({self.priorProb})")
        print("=" * 25)
        for category in self.categories:
            category.print()
        
        