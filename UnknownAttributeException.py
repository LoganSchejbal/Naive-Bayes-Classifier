#Simple error code to notify user that a given attribute does not exist
#Logan Schejbal

class UnknownAttributeException(Exception):
    "An Unknown or Misplace Attribute was entered"
    pass