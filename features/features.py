import hashlib
from customtkinter import *

def createPassword(text):
    return hashlib.sha256(text.encode()).hexdigest()