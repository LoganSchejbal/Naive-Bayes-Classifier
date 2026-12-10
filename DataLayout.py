#Represents the metadata file and stores all classes, attributes, and categories for future use
#Logan Schejbal

import re

import AttributeCategory

#Holds a category list and class list
class DataLayout:
    def __init__(self, filePath):
        self.categories = []
        self.classes = None
        
        #Read file and parse
        with open(filePath, "r") as file:
            for line in file:
                tokens = [token.strip() for token in re.split(r'[:,]', line.strip())]
                category = AttributeCategory.AttributeCategory(tokens[0])
                if tokens[0] == "class":
                    self.classes = category
                else:
                    self.categories.append(category)
                    
                for token in tokens[1:]:
                    category.addAttribute(token)
            file.close()
    
    #Returns list of categories
    def getCategories(self):
        return self.categories
    
    #returns list of classes
    def getClasses(self):
        return self.classes