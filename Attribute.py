#Basic data storage for low level items, essentially a tuple
#Logan Schejbal

#Stores an item's name and the number of occurances
class Attribute:
    #initialization method
    #Name to associate with item
    def __init__(self, name):
        self.name = name
        self.occurrence = 0
        self.condProb = 0.0
    
    #Increases the number of occurances of the item by 1
    def addOccurrence(self):
        self.occurrence += 1
    
    #returns the stored name of the object
    def getName(self):
        return self.name
    
    #returns an int of the quantity of counted instances
    def getOccurrences(self):
        return self.occurrence
    
    #Returns the conditional probability of an event based off of its occurance
    def getCondProb(self):
        return self.condProb
    
    #Returns a printable string
    def getPrintable(self):
        return f"{self.name} | {self.occurrence} | P({self.condProb})"
    
    #calculates the probability of a classifier given its pressence
    #total int the class's total number of occurances
    def calculateProb(self, total):
        if self.occurrence == 0:
            self.condProb = 1 / total
        else:
            self.condProb = self.occurrence / total