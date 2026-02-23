import os
from ctypes import cdll

# Specify the full path to the libzbar-64.dll file
libzbar_path = r"C:\Users\satya\Downloads\libzbar-64.dll"
cdll.LoadLibrary(libzbar_path)

# Import pyzbar after loading the library
from pyzbar.pyzbar import decode