#Primary file that runs the program
#Logan Schejbal

import DataLayout
import Model
import ListSelection
import CrossValidation

#Console Colors
COLOR_RED = '\033[31m'
COLOR_YELLOW = '\033[33m'
COLOR_BLUE = '\033[34m'
COLOR_RESET = '\033[0m'

#Walks user through creation of a Model object
def createModelMenu():
    #Metadata Reading
    #Makes a DataLayout object with the .meta file
    while(True):
        print()
        print("Please enter the metadata file's name")
        print(f"{COLOR_YELLOW}NOTE:{COLOR_RESET} All files to be used should be placed in the /data file")
        filePath = input("> ")
        try:
            metaData = DataLayout.DataLayout("data/" + filePath)
        except FileNotFoundError:
                print("This file could not be opened")
        else:
            print("Success! Contents Read")
            break
        
    #Model Training
    #Creates a Model object with DataLayout and the .train file
    while True:
        print()
        print("Please enter the name of the training data")
        print(f"{COLOR_YELLOW}NOTE:{COLOR_RESET} NOTE: ALl files to be used should be placed in the /data file")
        filePath = input("> ")
        try:
            with open("data/" + filePath, "r") as file:
                model = Model.Model(metaData, file)
                file.close()
        except FileNotFoundError:
            print(f"{COLOR_RED}ERROR: Unable to open file{COLOR_RESET}")
        except AttributeError:
            print(f"{COLOR_RED}ATTRIBUTE ERROR: A file may not be formatted correctly or files may have been given in the wrong order{COLOR_RESET}")
            return
        else:
            print("Success! Contents read.")
            break
        print()
    
    #Confirms model and saves it to given name for later recollection
    print("Would you like to save this model? y/n")
    selection = input("> ")
    if selection == "n":
        return None
    else:
        print("Please enter a name for this model:")
        modelName = input("> ")
        model.setName(modelName)
        return model
        
#Main program
models = []
print("=" * 50)
print()
print("Naive Bayes Model")
print("By Logan Schejbal")
print()
print("=" * 50)

#Main Menu Loop
while(True):
    print()
    print("Select a command by typing a number:")
    print("________")
    print(f"{COLOR_YELLOW}0.) Exit")
    print(f"{COLOR_YELLOW}1.) Create new Naive Bayes Model")
    print(f"{COLOR_YELLOW}2.) Print a Model")
    print(f"{COLOR_YELLOW}3.) Use a Model")
    print(f"{COLOR_YELLOW}4.) Retrain a model")
    print(f"{COLOR_YELLOW}5.) K-Fold Cross Validation")
    print(f"{COLOR_YELLOW}6.) Test a Model")
    print(COLOR_RESET)

    user_input = input("> ")

    #Switch for input
    match user_input:
        #EXIT
        case "0":
            exit()
        #Primary Model Creation
        case "1":
            model = createModelMenu()
            if model != None:
                models.append(model)
        #Print a model, its counts, and probabilities
        case "2":
            if models == []:
                print(f"{COLOR_RED}ERROR: No Models Exist. Please Create One{COLOR_RESET}")
                print(f"{COLOR_YELLOW}Entering Model Creation Menu...{COLOR_RESET}")
                models.append(createModelMenu())
                print(f"{COLOR_YELLOW}Returning to Original Menu{COLOR_RESET}")
                            
            print("Please select a model:")
            model = ListSelection.ListSelection(models).getSelection()
            if model != None:
                model.printTable()
            else:
                print(f"{COLOR_RED}ERROR: Model is Empty or Does Not Exist{COLOR_RESET}")
        #Standard use of a model
        #Takes a query/queries and classifies each
        #No Testing in this module only actual classification
        case "3":
            if models == []:
                print(f"{COLOR_RED}ERROR: No Models Exist. Please Create One{COLOR_RESET}")
                print(f"{COLOR_YELLOW}Entering Model Creation Menu...{COLOR_RESET}")
                models.append(createModelMenu())
                print(f"{COLOR_YELLOW}Returning to Original Menu{COLOR_RESET}")
                
            print("Please select a model:")
            model = ListSelection.ListSelection(models).getSelection()            
            if model == None:
                print(f"{COLOR_RED}ERROR: Model is Empty or Does Not Exist{COLOR_RESET}")
            else:
                print("Please select a command:")
                print("_" * 10)
                print(f"{COLOR_YELLOW}1.) Run a single query")
                print(f"2.) Run a file{COLOR_RESET}")
                selection = input("> ")
                #Single Query
                if selection == "1":
                    query = model.formQuery()
                    model.runQuery(query)
                #Multiple queries in a file
                elif selection == "2":
                    print("Please Enter a file name:")
                    print(f"{COLOR_YELLOW}NOTE:{COLOR_RESET} All files to be used should be placed in the /data file")
                    filePath = input("> ")
                    model.runQueries(filePath)
                else:
                    print(f"{COLOR_RED}ERROR: Unrecognized Command. Please enter a number from the options above.{COLOR_RESET}")
        #Model retraining
        #Reuses the DataLayout and the metadata to create a new count with a new file
        case "4":
            if models == []:
                print(f"{COLOR_RED}ERROR: No Models Exist. Please Create One{COLOR_RESET}")
                print(f"{COLOR_YELLOW}Entering Model Creation Menu...{COLOR_RESET}")
                models.append(createModelMenu())
                print(f"{COLOR_YELLOW}Returning to Original Menu{COLOR_RESET}")
                
            print("Please select a model:")
            model = ListSelection.ListSelection(models).getSelection()            
            if model == None:
                print(f"{COLOR_RED}ERROR: Model is Empty or Does Not Exist{COLOR_RESET}")
            else:
                print("Please enter a file to train:")
                print(f"{COLOR_YELLOW}NOTE:{COLOR_RESET} All files to be used should be placed in the /data file")
                filePath = input("> ")
                try:
                    with open("data/" + filePath, "r") as file:
                        model.reTrain(file)
                        file.close()
                except FileNotFoundError:
                    print(f"{COLOR_RED}ERROR: Unable to open file{COLOR_RESET}")
        #K-Fold Crossvalidation
        #Does not reuse models created above
        #Creates a new CrossValidation object to preform this operation
        #CrossValidation uses a FoldModel which extends the original model
        case "5":
            validationModel = CrossValidation.CrossValidation()
            validationModel.run()
        case "6":
            if models == []:
                print(f"{COLOR_RED}ERROR: No Models Exist. Please Create One{COLOR_RESET}")
                print(f"{COLOR_YELLOW}Entering Model Creation Menu...{COLOR_RESET}")
                models.append(createModelMenu())
                print(f"{COLOR_YELLOW}Returning to Original Menu{COLOR_RESET}")
                
            while (True):
                print()
                print("Please select a model:")
                model = ListSelection.ListSelection(models).getSelection()
                if model == None:
                    print(f"{COLOR_RED}ERROR: Model is Empty or Does Not Exist{COLOR_RESET}")
                else: 
                    break
                    
            while (True):
                print()
                print("Please enter the name of your test file:")
                print(f"{COLOR_YELLOW}NOTE:{COLOR_RESET} All files to be used should be placed in the /data file")
                filePath = input("> ")
                try:
                    with open("data/" + filePath, "r") as file:
                        model.buildMatrix()
                        model.runTest(file)
                        print("Displaying Reults:")
                        model.retrieveMatrix()
                        model.displayMeasurements()
                except FileNotFoundError:
                    print(f"{COLOR_RED}ERROR: Unable to open file{COLOR_RESET}")
                else:
                    break
        #Unrecognized input
        case _:
            print(f"{COLOR_RED}ERROR: Unrecognized Command. Please enter a number from the options above.{COLOR_RESET}")