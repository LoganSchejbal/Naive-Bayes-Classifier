#Specialized model for running a cross verification check
#Logan Schejbal

import re

from Model import Model
import Classes

#Creates a temporary model to run on a fold
class FoldModel(Model):
    
    #initialization method
    #data list[string] holds an unparsed line of training data
    #dataLayout DataLayout holds all categories and attributes
    def __init__(self, data, dataLayout):
        self.dataLayout = dataLayout
        self.classes = Classes.Classes(dataLayout)
        self.name = ""
        #Splits and adds training data to model
        for line in data:
            tokens = [token.strip() for token in re.split(r'[,]', line.strip())]
            self.classes.addOccurances(tokens.pop(), tokens)
        self.classes.calculateProb()

    #Runs the a fold on the model constructed
    #fold list[string] holds unparsed queries that will be processed in this fold
    def runFold(self, fold):
        correctCount = 0
        #splits and run each query
        for line in fold:
            tokens = [token.strip() for token in re.split(r'[,]', line.strip())]
            query = tokens[0 : self.classes.getCategorySize()]
            result = self.classes.runQuery(query[0 : len(query)], False)
            if tokens[-1] == result:
                correctCount += 1
        #Returns the ratio of correct predictions to total
        return (correctCount / len(fold))