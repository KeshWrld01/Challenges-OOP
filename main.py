class Contact:
    def __init__(self, name, number):
        self.name =name
        self.number = number

    def __str__(self):
        return self.name + " : " + self.number
    
contact = []
contact.append(Contact("Alice","2546744367"))
contact.append(Contact("Brian","2542345464"))

for c in contact:
    print(c)
