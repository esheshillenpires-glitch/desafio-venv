import os
from dotenv import load_dotenv

load_dotenv(r"C:\Users\esheshillen.pires\Desktop\fundamentos-python\desafio_venv\.venv\.env")

API_key = os.getenv("API_KEY")
print(f"A API_KEY é: {API_key}")