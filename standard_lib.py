import random
from datetime import datetime
import os

ranndom_number = random.randint(1,19)
print(f"the random number is{ranndom_number}")

current_time = datetime.now()
print(f"the current time is {current_time}")

current_dir = os.getcwd()
print(f"the current directory is {current_dir}")
