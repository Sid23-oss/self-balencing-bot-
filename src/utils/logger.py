import logging



logger = logging.getLogger("__main__") #soi the logger is made for evry file 

#this creates a logger object that point to a file name whic is gioven by the __name __
logging.basicConfig(
    filename="/home/tester/sidarth/SID-OSS-GIT/self-balencing-bot/logs/logs.text",
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S"
)
#the base config can only be doen only one and tioime 
# and this will be the root logger and all the logger varible that is created will pass through this 
# the baove way is which way to porpley create the logger  formt to save int he file 

#th above helps to ltell how the outpu log format should be 
formatter = logging.Formatter(
    fmt="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S"
)
#this s used to  ser the logger level

logger.setLevel(logging.INFO)

#eevry time younset a formatter you have to set the handler 
handler = logging.StreamHandler()
handler.setFormatter(formatter)
logger.addHandler(handler)

def startup_logger(): #
    
    #this si used to set the root logger 
    #and evry othe rlogger is the decendent of the root logger message travel through the root 
    logger.info("started the program ")


'''
--> this basic confiog creates the main logger root and the file  where the logs get stored 
-->set level fo the log 
-->formatter that gives the lay out for the starter 
'''

def eop():

    logger.info("the program has ended ")


'''

--> the prblme is that the path that i have given is hard coded but  to amke it more dynamic use 

from pathlib import Path
LOG_DIR = Path(__file__).resolve().parent.parent.parent / "logs"\

--> this will make this more dynamic and even if you change the direcloty it will 
be the best these are all the finl correction that you have to 


'''