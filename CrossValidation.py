#Contains the k-fold cross validation functionality for testing purposes
#Logan Schejbal

import FoldModel
import DataLayout

#Console text colors
COLOR_RED = '\033[31m'
COLOR_YELLOW = '\033[33m'
COLOR_BLUE = '\033[34m'
COLOR_RESET = '\033[0m'

#COntains only two functions, but builds k models and runs a cross verification on each fold
class CrossValidation:
    
    #Initialization Method
    #Gathers all information needed inside the method
    def __init__(self):
        #Metadata dile gathering
        while(True):
            print()
            print("Please enter the metadata file's name")
            print(f"{COLOR_YELLOW}NOTE:{COLOR_RESET} All files to be used should be placed in the /data file")
            filePath = input("> ")
            try:
                self.metaData = DataLayout.DataLayout("data/" + filePath)
            except FileNotFoundError:
                    print(f"{COLOR_RED}ERROR: This file could not be opened{COLOR_RESET}")
            else:
                print("Success! Contents Read")
                break
        
        #Training Data File
        while(True):
            print()
            print("Please enter the name of the training data")
            print(f"{COLOR_YELLOW}NOTE:{COLOR_RESET} NOTE: ALl files to be used should be placed in the /data file")
            filePath = input("> ")
            try:
                with open("data/" + filePath, "r") as file:
                    self.data = []
                    for line in file:
                        self.data.append(line.rstrip())
                    file.close
            except FileNotFoundError:
                print(f"{COLOR_RED}ERROR: This file could not be opened{COLOR_RESET}")
            else:
                break
        
        #Ask for k
        while(True):
            print()
            print("Please enter a number for k:")
            self.k = int(input("> "))
            if self.k < 1 or self.k >= len(self.data):
                print(f"{COLOR_RED}ERROR: k value must be greater than 0 and less than data size{COLOR_RESET}")
            else:
                break
      
    #Runs the cross verification model on k folds      
    def run(self):
        #determines the size of each fold
        totalAverage = -1
        foldSize = int(len(self.data) / self.k)
        remainder = len(self.data) % self.k
        sizes = []
        #split remainders
        for i in range(self.k):
            sizes.append(foldSize)
        while remainder != 0:
            for fold in range(self.k):
                sizes[fold] += 1
                remainder -= 1
                if remainder == 0:
                    break
        leftBound = 0
        averages = []
        
        #Creates a model, tests it against the fold, and repeats k times
        for i, fold_size in enumerate(sizes):
            rightBound = leftBound + fold_size
            foldedData = self.data[0 : leftBound]
            foldedData.extend(self.data[rightBound : len(self.data)])
            model = FoldModel.FoldModel(foldedData, self.metaData)
            averages.append(model.runFold(self.data[leftBound : rightBound]))
            print(f"Fold {i + 1} Average: {averages[i] * 100}%")
            print(f"Fold {i + 1} Bounds: {leftBound + 1} - {rightBound}")
            leftBound = rightBound
        total = 0
        
        #Average compitation
        for average in averages:
            total += average
        totalAverage = total / self.k
        print(f"Cross Validation Total Average: {totalAverage * 100}%")
