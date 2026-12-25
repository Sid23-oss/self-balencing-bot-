from src.utils.logger import startup_logger #us ethe dot operator file inside a file 
from src.utils.logger import eop
print("building")
startup_logger()

for i in  range(12):
    if(i//2 ==0):
        print("@")

eop()

#THIS SI COMPLETY IN THE TESTING PAHSE AND HENCE THIS SI THE ONLY TYHING THAT IS HAPPNING 