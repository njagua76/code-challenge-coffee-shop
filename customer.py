class Customer:
    def __init__(self, name):
        self.name = name  # assign the name

    @property # this one will let us access the customer's name
    def name(self):
        return self._name # returns the hidden value

    @name.setter   #(the setter: runs when we do customer.name)
    def name(self, value):
        if not isinstance(value, str):   # check if it's a string
            raise Exception("Name must be a string")
        if not (1 <= len(value) <= 15):     #between 1 - 15 characters
            raise Exception("Name must be between 1 and 15 characters")
        
        # if it's good store in a hidden variable
        self._name = value
if __name__ == "__main__":
    c = Customer("John")
    print(c.name)        

