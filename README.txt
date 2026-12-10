INFO: This program was created to test a Naive Bayes Classifier Model.
Functions of the program include
    - Training from a given training file
    - Storage of several models
    - Priniting of underlying data structures inside a model
    - Computing prior and conditional probabilities
    - Applying Laplace Smoothing to relevant data
    - Classifying a query based on given training data
    - Model Retraining retaining the associated metadata
    - K-Fold Cross Validation analysis
    - Model Testing along with diagnostic measures of model preformance

COMPILING: With a Python enviroment installed and configured, change the directory to the program or project file.
Next, in the console, type "python main.py"
If the program does not run check that all python files and dependencies are present (there are a total of 12 "*.py" files)


USE:
    1. Creating a model 
        - Run program
        - Type "1" for a model creation menu
        - Enter a metadata file name 
            - File should be placed in the "/data/" file
        - Enter a training file name
            - File should be placed in the "/data/" file
        - Type "y" to save the file or "n" to discard model
        - Give the model a name for future reference
    2. Print a model's counts and probabilities
        - Create a Model
        - Type "2" to select model prinitng
        - Type the associated number for the model you want
    3. Use a Model To Classify a query/file
        - Create a Model
        - Type "3" to select model classification
        - Type the associated number for the model you want
        - Type "1" to classify a single query
            - Type the associated number for each desired attribute in each category
        - OR type "2" to classify a file
            - Type the name of the file you wish to classify
                - File should be placed in the "/data/" file\
            - Type "y" to print the calculated probabilities in the finished file
            - OR Type "n" to not include the probabilities in the output
            - Enter the name of the output file (without inclusion of a .txt)
    4. Model Retraining 
        - Create a model
        - Type "4" to select model Retraining
        - Type the associated number for the model you want
        - Type the name of the new file to train the model on
    5. k-Fold Cross-Verification
        - Type "5" to select cross-verification
        - Enter a metadata file name 
            - File should be placed in the "/data/" file
        - Enter a training file name
            - File should be placed in the "/data/" file
        - Enter any number for "k" between 0 and the total amount of training data entries
    6. Model Testing
        - Create a model
        - Type "6" to select model testing
        - Type the associated number for the model you want
        - Enter the test file
            - File should be placed in the "/data/" file

DATA FORMATS:
    metaData
        category1:attribute1,attribute2,...,attributeN
        category2:attribute1,attribute2,...,attributeN
        ...
        categoryN:attribute1,attribute2,...,attributeN
        class:class1,class2,...,classN

    Training data
        attributeA,attributeB,...,attributeC,classD
        attributeE,attributeF,...,attributeG,classH
        ...
        attributeI,attributeJ,...,attributeK,classL

        -Note: The attributes for each line of training should match the order of the categories in the metaData file

    Testing data
        attributeA,attributeB,...,attributeC([Optional:],classD)
        attributeE,attributeF,...,attributeG([Optional:],classH)
        ...
        attributeI,attributeJ,...,attributeK([Optional:],classL)

        -Note: The attributes for each line of training should match the order of the categories in the metaData file
