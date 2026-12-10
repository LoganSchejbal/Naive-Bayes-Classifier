#Collection of attributes with its own name

import Attribute
from UnknownAttributeException import UnknownAttributeException

#Holds all attributes under this category
class AttributeCategory:
    #initialization function
    #name string what this category is refered to as
    #attributes [Attribute] - empty at init
    #laplaceSmoothing boolean informing the user if this category requires Laplace Smoothing (an attribute has a zero occurance rate)
    def __init__(self, name):
        self.catName = name
        self.attributes = []
        self.laplaceSmoothing = False
    
    #Adds an attribute to the list attributes
    #name string the name of the attribute to be created
    def addAttribute(self, name):
        self.attributes.append(Attribute.Attribute(name))
    
    #returns the name of this category
    def getName(self):
        return self.catName
    
    #returns the list of attribute objects
    def getAttributes(self):
        return self.attributes
    
    #increases the occurance count of an attribute with the name "name"
    #name string denotes the targeted attribute
    def addOccurrence(self, name):
        for attribute in self.attributes:
            if attribute.getName() == name:
                attribute.addOccurrence()
                return
        raise UnknownAttributeException()
    
    #triggers the category to calculate the probability of each occurance
    #should only be used once the counts are finalized
    #occurences int refers to the total number of occurances that the class has
    def calculateProb(self, occurences):
        #Laplace Smoothing
        for attribute in self.attributes:
            if attribute.getOccurrences() == 0:
                self.laplaceSmoothing = True
                break
        
        #Calculate Conditional Probability
        for attribute in self.attributes:
            if self.laplaceSmoothing:
                attribute.calculateProb(occurences + len(self.attributes))
            else:
                attribute.calculateProb(occurences)
                
    #searches the list and returns the targeted attribute
    #attrName string name of the object to be returned
    def findAttribute(self, attrName):
        for attribute in self.attributes:
            if attribute.getName() == attrName:
                return attribute
        return None
                
    #Prints the contents of this object to console
    def print(self):
        print(self.catName)
        print(f"Laplace Smoothing Applied: {self.laplaceSmoothing}")
        print("_" * 10)
        for attribute in self.attributes:
            print(f"\t{attribute.getPrintable()}")