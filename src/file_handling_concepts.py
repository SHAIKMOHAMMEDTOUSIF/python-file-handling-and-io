
#Files
# Files
# ├── 1. Text Files
# │   ├── .txt
# │   ├── .csv
# │   ├── .json
# │   ├── .py
# │   └── .html
# │
# └── 2. Binary Files
#     ├── Images (.jpg, .png)
#     ├── Audio (.mp3)
#     ├── Video (.mp4)
#     ├── PDF (.pdf)
#     └── Executables (.exe)




# what is file handling in python?

"""file handling in python is process of creating the files and opening, reading,writing,appending
modifying the files using python code"""

# Situation	                How Python file handling helps

# Student marks	            Save marks in a file and read them later
# Shopping list	            Store items so they are available next time

# Remember the difference:

# - A variable stores information while your program is running.
# - A file stores information on your computer so that it can be used later.



# How to open a file in Python

""" 
Python provides the built-in open() function.

===> file = open("filename.txt", "mode") --syntax

open() — opens a file.
"filename.txt" — the name or path of the file.
"mode" — tells Python what you want to do with the file.
file — a variable that refers to the opened file.


"""

# the most important files modes are 

#1) r- Read        - open("filename.txt","r")
"""
open an existing file and ol=nly read its content.without changing or adding it

if the file does not exist means it gives an error


"""

#2) w -  Write           - open("filename.txt","w")

"""
it creates a new file 
or overwrites the exisiting file 

means if you want to write the content in a existing file . the content which is already present in the 
file is erased or cleared and add the new content which you write or add.

"""


#3) a - append              - open("filename.txt", "a")

"""
it adds the new content at the end of the existing file without deleting or removing it.
 and creates the file if the file doesn't exist

"""


#4) x - exclusive creation          - open("filenmae.txt","x")

"""
it creates a new file if the same name file doesn't exist means

if the file with same name is already exist means it gives an error

"""


#5) "r+"        - read and write    - open("filename.txt","r+")

"""Read and write	Opens an existing file 

for both reading and writing without immediately deleting its contents."""
    
    
#6) "w+"         - write and read       - open("filename.txt","w+")

"""Write and read	Opens a file 

for both writing and reading. Creates it if needed or truncates it if it already exists."""

    
#7) "a+"        - append and read       - open("filename.txt","a+")

"""Append and read	Allows reading and appending. 

Creates the file if it doesn't exist; writes go to the end."""




# #) Binary files

# "b"	- Binary	- Used with another mode for binary data, such as "rb"

# Binary files store information as bytes.
#  They are commonly used for images, audio, videos, PDFs, and other data formats.
# Examples include .jpg, .png, .mp3, and .pdf

# with open("image.jpg", "rb") as file:
#     content = file.read()





# File Modes
# |
# +-- 1. Text Modes (default)
# |   |
# |   +-- r   = Read
# |   +-- w   = Write / overwrite
# |   +-- a   = Append
# |   +-- x   = Create a new file
# |   +-- r+  = Read and write
# |   +-- w+  = Write and read
# |   +-- a+  = Append and read
# |
# +-- 2. Binary Modes (add b)
# |   |
# |   +-- rb  = Read binary
# |   +-- wb  = Write binary / overwrite
# |   +-- ab  = Append binary
# |   +-- xb  = Create binary file
# |   +-- rb+ = Read and write binary
# |   +-- wb+ = Write and read binary
# |   +-- ab+ = Append and read binary
