class FileHandler:
    def __init__(self, filename): #Constructor
        self.filename = filename
        print(f"Opened {self.filename}")

    def __del__(self): # Destructor
        print(f"Closed and cleaned up {self.filename}")
f = FileHandler("data.txt") #Triggers __init__
del f #Triggers __del__