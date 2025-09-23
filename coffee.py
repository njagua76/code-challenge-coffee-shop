class Coffee:
    def __init__(self, name):
        self._name = None
        self.name = name

    @property
    def name(self):
        return self._name
    
    @name.setter 
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Coffee name must be a string.")
        if len(value) < 3:
            raise Exception("Coffee name must be at leats 3 characters long")
        if len(value) > 15:
            raise Exception("Coffee name is too long.")
        self._name = value

if __name__ == "__main__":
  c = Coffee("Espresso")
  print(c.name)

            

    