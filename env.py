import os
from dotenv import load_dotenv

load_dotenv()

print(os.getenv("EMAIL_USER"))
print(os.getenv("EMAIL_PASS"))
