class employee:
    def __init__(self,name):
        self.name = name

    def info(self):
        print(f"Employee name is {self.name}")

e1 = employee("Johhn")
e1.info()        