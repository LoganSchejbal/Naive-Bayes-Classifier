#Confusion matrix to track measures of the model
#Logan Schejbal

import UnknownAttributeException

#Console Colors
COLOR_RED = '\033[31m'
COLOR_YELLOW = '\033[33m'
COLOR_BLUE = '\033[34m'
COLOR_RESET = '\033[0m'

#Confusion matrix that can compute various measures and store data
class Matrix:
    
    #Initialization method
    #classes list[string] list of classes for labels
    def __init__(self, classes):
        self.table = []
        self.classes = classes
        for i in self.classes:
            row = []
            for i in self.classes:
                row.append(0)
            self.table.append(row)
    
    #searches the class list to find the x/y positions for a class
    #name string class that we need the position of        
    def searchClasses(self, name):
        for i, element in enumerate(self.classes):
            if element == name:
                return i
        raise UnknownAttributeException
     
    #returns the value at (actual, predicted)
    #actual string class name selected from actual axis
    #predicted string class name from predicted axis       
    def getElement(self, actual, predicted):
        try:
            x = self.searchClasses(predicted)
            y = self.searchClasses(actual)
            return self.table[y][x]
        except UnknownAttributeException:
            print(f"{COLOR_RED}ERROR: Unknown Class Passed to function:{COLOR_RESET} {actual}, {predicted}")
            print(self.classes)
            return 0
    
    #adds an instance to the value at (actual, predicated)
    def addInstanceOf(self, actual, predicted):
        try:
            x = self.searchClasses(predicted)
            y = self.searchClasses(actual)
            self.table[y][x] += 1
        except UnknownAttributeException:
            print(f"{COLOR_RED}ERROR: Unkown Class Passed to function:{COLOR_RESET} {actual}, {predicted}")
            print(self.classes)
        
    #MEASURES
    #______________
    
    #Accuracy of all queries
    def getOverallAccuracy(self):
        tp = 0
        tn = 0
        fp = 0
        fn = 0
        for element in self.classes:
            tp += self.getTruePos(element, element)
            tn += self.getTrueNeg(element, element)
            fp += self.getFalsePos(element, element)
            fn += self.getFalseNeg(element, element)
        return (tp + tn) / (tp + tn + fp + fn)
        
    #Returns the tp/tn/fp/fn of (actual, predicted)
    def getTruePos(self, actual, predicted):
        return self.getElement(actual, predicted)
    
    def getFalsePos(self, actual, predicted):
        try:
            x = self.searchClasses(predicted)
            y = self.searchClasses(actual)
            fp = 0

            for i in range(len(self.classes)):
                if i != y:
                    fp += self.table[i][x]

            return fp
        except UnknownAttributeException:
            print(f"{COLOR_RED}ERROR: Unknown Class Passed to function:{COLOR_RESET} {actual}, {predicted}")
            print(self.classes)
            return 0
     
    def getFalseNeg(self, actual, predicted):
        try:
            x = self.searchClasses(predicted)
            y = self.searchClasses(actual)
            fn = 0

            for i in range(len(self.classes)):
                if i != x:
                    fn += self.table[y][i]

            return fn
        except UnknownAttributeException:
            print(f"{COLOR_RED}ERROR: Unknown Class Passed to function:{COLOR_RESET} {actual}, {predicted}")
            print(self.classes)
            return 0    
                
    def getTrueNeg(self, actual, predicted):
        try:
            x = self.searchClasses(predicted)
            y = self.searchClasses(actual)
            tn = 0

            for a in range(len(self.classes)):
                if a != y:
                    for b in range(len(self.classes)):
                        if b != x:
                            tn += self.table[a][b]

            return tn
        except UnknownAttributeException:
            print(f"{COLOR_RED}ERROR: Unknown Class Passed to function:{COLOR_RESET} {actual}, {predicted}")
            print(self.classes)
            return 0
        
    #prints the confusion table        
    def print(self):
        for i, element in enumerate(self.table):
            print(self.table[i])
    
    #prints the confusion table in a special, well formatted way (preferred but may become out of order in some cases)
    def fancyPrint(self):
        #handle long names
        printedNames = []
        for element in self.classes:
            if len(element) > 7:
                printedNames.append(element[0 : 5] + ".")
            else:
                printedNames.append(element)
        print("\t" * ((len(self.classes) // 2) + 1), "Predicted")
        print("_" * (9 * len(self.classes) + 10))
        print(end="\t|\t")
        for element in range(len(printedNames)):
            print(printedNames[element], end="\t")
        print()
        for i, actual in enumerate(self.classes):
            if i == len(self.classes) // 2:
                print("Actual", end="\t|")
            else:
                print(end="\t|")
            print(printedNames[i], end= "\t")
            for predicted in self.classes:
                print(self.getElement(actual, predicted), end="\t")
            print()
        print()  
        
    #Measures of either selected target or the entire table:
    #_____________________________
    def getPrecision(self, target):
        return self.getTruePos(target, target) / (self.getTruePos(target, target) + self.getFalsePos(target, target))
    
    def getRecall(self, target):
        return self.getTruePos(target, target) / (self.getTruePos(target, target) + self.getFalseNeg(target, target))

    def getFMeasure(self, target):
        return (2 * self.getPrecision(target) * self.getRecall(target)) / (self.getPrecision(target) + self.getRecall(target))
    
    def getOverallPrecision(self):
        average = self.getPrecision(self.classes[0])
        for element in self.classes[1:len(self.classes)]:
            average = (average + self.getPrecision(element)) / 2
        return average
    
    def getOverallRecall(self):
        average = self.getRecall(self.classes[0])
        for element in self.classes[1:len(self.classes)]:
            average = (average + self.getRecall(element)) / 2
        return average    

    def getOverallFMeasure(self):
        average = self.getFMeasure(self.classes[0])
        for element in self.classes[1:len(self.classes)]:
            average = (average + self.getFMeasure(element)) / 2
        return average