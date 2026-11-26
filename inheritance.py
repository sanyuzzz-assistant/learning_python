class employees:
    def __init__(self, name, id):
        self.name = name
        self.id = id
    def showdetails(self):
        print(f"the id of employees: {self.id} is {self.name}")

e = employees("John", 101)
e.showdetails()