import os
from dotenv import load_dotenv


load_dotenv()

VAT_RATE = float(os.getenv("CURRENT_VAT"))
print(VAT_RATE)