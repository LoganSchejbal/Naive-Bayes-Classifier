#Container for instances of Classification
#Logan Schejbal

import Classification

#Console text colors
COLOR_BLUE = '\033[34m'
COLOR_RESET = '\033[0m'

#Holds a list of Classification objects and handles implementation of various methods
class Classes:
    #iniitialization function
    #dataLayout (DataLayout) created object from the metadata to create structure
    def __init__(self, dataLayout):
        classesList = dataLayout.getClasses().getAttributes()
        self.dataLayout = dataLayout
        self.classes = []
        for classification in classesList:
            self.classes.append(Classification.Classification(classification.getName(), dataLayout))
    
    #returns the number of categories provided in the .meta file
    def getCategorySize(self):
        return len(self.dataLayout.getCategories())
    
    def getClassList(self):
        classList = []
        for element in self.classes:
            classList.append(element.getName())
        return classList 
    
    #Takes a list of attribute names and matches and increment their counter
    #classifier (Classification) what classification this attribute is located in
    #attributeList [string] list of names of each attribute to increment 
    def addOccurances(self, classifier, attributeList):
        for classification in self.classes:
            if classification.getName() == classifier:
                classification.addAttributeOccurrences(attributeList)
                break
    
    #Triggers each classification to calulate the prior and conditional probabilities they are associated with
    def calculateProb(self):
        total = 0
        for classification in self.classes:
            total += classification.getOccurrences()
        for classification in self.classes:
            classification.calculateProb(total)
    
    #preforms the opperations necessary to classify a query
    #query [string] what attributes has occured
    #doPrint boolean control to tell the method whether this operation should be printed to the console
        #Usually False when writing to a file instead
    def runQuery(self, query, doPrint):
        probabilities = []
        for classification in self.classes:
            probabilities.append(classification.runQuery(query))
        classNum = 0
        maxIndex = 0
        for probability in probabilities:
            if probability > probabilities[maxIndex]:
                maxIndex = classNum
            if doPrint:
                print(f"P({self.classes[classNum].getName()}) = {probability}")
            classNum += 1
        if doPrint:
            print(f"The model classifies query as: {COLOR_BLUE}{self.classes[maxIndex].getName()}{COLOR_RESET}")
        return self.classes[maxIndex].getName()
        
    #Functionally equivalent to the runQuery method, but runs a given file as a list of queries instead of a single query
    def runQueryFile(self, query, file, printProb):
        probabilities = []
        file.write("\n")
        file.write(", ".join(query))
        #Calulates the probability of each class
        for classification in self.classes:
            probabilities.append(classification.runQuery(query))
        classNum = 0
        maxIndex = 0
        #finds the larges
        for probability in probabilities:
            if probability > probabilities[maxIndex]:
                maxIndex = classNum
            if printProb == "y":
                file.write(f"\nP({self.classes[classNum].getName()}) = {probability}")
            classNum += 1
        file.write(f"\nThe model classifies query as: {self.classes[maxIndex].getName()}")
    
    #Triggers all children objects to print their contents to the console
    def print(self):
        for classification in self.classes:
            classification.print()