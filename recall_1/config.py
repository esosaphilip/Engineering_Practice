import os
from dotenv import load_dotenv
import datetime

load_dotenv()


hours = int(os.getenv("OPENING_HOUR"))


def validate_open_hours():
    t = datetime.datetime.now().hour
    if t < hours:
        raise ValueError("We are close, but you can pick your Order at opening hours")