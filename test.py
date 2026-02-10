class employee:
    def __init__(self,name):
        self.name = name

    def info(self):
        print(f"Employee name is {self.name}")

e1 = employee("Johhn")
e2 = employee("Smith")
e1.info()
e2.info()        
