#Model Class
#Logan Schejbal

import Classes
import ListSelection
import re
import Matrix

#Console text Colors
COLOR_RED = '\033[31m'
COLOR_YELLOW = '\033[33m'
COLOR_BLUE = '\033[34m'
COLOR_RESET = '\033[0m'

#Base Object that stores counts and cattegories to classify objects
class Model:
    #initialization method
    #dataLayout (DataLayout) created from a .meta file
    #file (File) training data
    def __init__(self, dataLayout, file):
        self.dataLayout = dataLayout
        self.classes = Classes.Classes(dataLayout)
        self.name = ""
        for line in file:
            tokens = [token.strip() for token in re.split(r'[,]', line.strip())]
            self.classes.addOccurances(tokens.pop(), tokens)
        self.classes.calculateProb()
    #Gives the model a name for future reference
    def setName(self, name):
        self.name = name

    #Retrieves a given name
    def getName(self):
        return self.name
    
    #Reuses the dataLayout to create new counts
    def reTrain(self, file):
        self.classes = Classes.Classes(self.dataLayout)
        for line in file:
            tokens = [token.strip() for token in re.split(r'[,]', line.strip())]
            self.classes.addOccurances(tokens.pop(), tokens)
        self.classes.calculateProb()

    #Prints a models contents (categories, attributes, counts, and probabilities)
    def printTable(self):
        self.classes.print()
        
    #Manual creation of a query inside a program
    def formQuery(self):
        categories = self.dataLayout.getCategories()
        query = []
        for category in categories:
            while (True):
                print(f'''Category: "{category.getName()}"''')
                selection = ListSelection.ListSelection(category.getAttributes()).getSelection()
                if selection == None:
                    print(f"{COLOR_RED}ERROR: Invalid Selection. Please Try Again")
                    print()
                else:
                    query.append(selection.getName())
                    break
        return query
    
    #Runs any given query (standard for single queries)
    #Query [string]
    def runQuery(self, query):
        self.classes.runQuery(query, True)
    
    #Runs a file and extracts each line and treats them as a query
    #filePath string notes the path to the .test file
    def runQueries(self, filePath):
        print(f"{COLOR_YELLOW}Optional:{COLOR_RESET} Would you like to print the calculated probabilities? y/n")
        printProb = input("> ")
        print("Please enter a file name to save results to:")
        classFilePath = input("> ")
        try:
            #.test file
            with open("data/" + filePath, "r") as file:
                #Output File
                with open(classFilePath + ".txt", "w") as classFile:
                    #Extracts lines and splits it into a query
                    for line in file:
                        tokens = [token.strip() for token in re.split(r'[,]', line.strip())]
                        #Runs a query
                        #if class is included in .test file
                        #ignores defined class
                        if len(tokens) > self.classes.getCategorySize():
                            query = tokens[0 : self.classes.getCategorySize()]
                            self.classes.runQueryFile(query, classFile, printProb)
                        #if class is left out
                        else:
                            self.classes.runQueryFile(tokens, classFile, printProb)
                    file.close
        except FileNotFoundError:
            print(f"{COLOR_RED}ERROR: Unable to open file{COLOR_RESET}")
    
    def buildMatrix(self):
        self.confusionMatrix = Matrix.Matrix(self.classes.getClassList())
    
    def runTest(self, file):
        for line in file:
            tokens = [token.strip() for token in re.split(r'[,]', line.strip())]
            #Runs a query
            #if class is included in .test file
            if len(tokens) > self.classes.getCategorySize():
                query = tokens[0 : self.classes.getCategorySize()]
                self.confusionMatrix.addInstanceOf(tokens[-1], self.classes.runQuery(query, False))
            #if class is left out
            else:
                print(f"{COLOR_RED}Error: line is missing a class{COLOR_RESET}")
                return
        print("Success! Model Tested")
    
    def retrieveMatrix(self):
        self.confusionMatrix.fancyPrint()
        
    def displayMeasurements(self):
        for element in self.classes.getClassList():
            print(f"{COLOR_BLUE}{element}:{COLOR_RESET}", end ="\t")
            print(f"\t{COLOR_YELLOW}Precision{COLOR_RESET} = {self.confusionMatrix.getPrecision(element)}", end="\t")
            print(f"{COLOR_YELLOW}Recall{COLOR_RESET} = {self.confusionMatrix.getRecall(element)}", end ="\t")
            print(f"{COLOR_YELLOW}F-Measure{COLOR_RESET} = {self.confusionMatrix.getFMeasure(element)}")
        print("_" * 125)
        print(f"{COLOR_BLUE}Overall{COLOR_RESET}")
        print("-" * 15)
        print(f"{COLOR_YELLOW}Accuracy{COLOR_RESET} = {self.confusionMatrix.getOverallAccuracy()}", end = "\t")
        print(f"{COLOR_YELLOW}Precision{COLOR_RESET} = {self.confusionMatrix.getOverallPrecision()}", end="\t")
        print(f"{COLOR_YELLOW}Recall{COLOR_RESET} = {self.confusionMatrix.getOverallRecall()}", end ="\t")
        print(f"{COLOR_YELLOW}F-Measure{COLOR_RESET} = {self.confusionMatrix.getOverallFMeasure()}")
            