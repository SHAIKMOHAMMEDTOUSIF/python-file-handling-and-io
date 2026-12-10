# # Problem 1 — Personal Notes Manager
# # Level 1 · Beginner
# # File modes: "w" and "r"
# # Problem statement
# # Create a program that asks the user to enter a personal note, saves it in notes.txt, and then reads and displays the saved note.
# # How to approach the solution
# # Before writing code, think about the steps:
# # 1. We need text from the user, so use input().
# # 2. We want to save new content, so use "w".
# # 3. We want to retrieve that content, so use "r".
# # 4. Use a function to separate saving from displaying.


# def save_note():
#     note=input("Enter your note :")
#     with open("note.txt","w") as file:
#         file.write(note+"\n")

#     print("\nyour note is saved successfully.!")

# def read_note():
#     with open("note.txt","r") as file:
#         content=file.read()
#         print("\n it is displaying your saved note :",content)

# save_note()
# read_note()



# # Problem 2 — Shopping List Manager
# # Level 1 · Beginner
# # File modes: "a" and "r"
# # Problem statement
# # Ask the user how many shopping items they want to add. Save each item in shopping.txt, then display the complete shopping list, including items from earlier runs.
# # How to approach the solution
# # - Use an integer to store the number of items.
# # - Use a loop to collect multiple item names.
# # - Use append mode to preserve existing items.
# # - Use read mode to display all saved items.

# def add_items():
#     count=int(input("enter the number how many items you want add : "))
#     with open("shopping_list.txt","a") as file:

#         for i in range(count):
#             items=input("enter the items:").strip().title()
#             file.write(items + "\n")

# def display_items():
#     try:
#         with open("shopping_list.txt","r") as file:
#             items=file.readlines()
#         print("\n Shopping List")

#         for i in range(len(items)):
#             print(i+1,items[i].strip())

#     except FileNotFoundError:
#         print("shopping list does not exist yet")

# add_items()
# display_items()




# # Problem 3 — Student Marks Analyzer
# # Level 2 · Conditions and calculations
# # File modes: "w" and "r"
# # Problem statement
# # Collect student names and marks, save them in marks.txt, and read the file to display each student's result as Pass or Fail.
# # Assume a mark of 40 or more means Pass.
# # How to approach the solution
# # 1. Ask how many students you want to enter.
# # 2. Use a loop to collect names and marks.
# # 3. Save each record in name,marks format.
# # 4. Reopen the file in read mode.
# # 5. Split each record into two fields.
# # 6. Convert the marks from text into a number.
# # 7. Use an if-else statement to decide Pass or Fail.


# def student_marks():
#     number_of_students=int(input("enter the number of students :"))
#     with open("students_marks.txt","w") as file:
#         for i in range(number_of_students):
#             name=input("enter the name of student :").strip().title()
#             marks=float(input("enter the student marks :"))
#             file.write(f"{name},{marks}\n")

# def analyze_marks():
#     with open("students_marks.txt","r") as file:
#         for each_line in file:
#             name,marks=each_line.strip().split(",")
#             marks=float(marks)

#             if marks >=45:
#                 print(name," - pass")
#             else:
#                 print(name," - fail")

# student_marks()
# analyze_marks()






# # Problem 4 — Expense Tracker
# # Level 2 · Accumulation
# # File modes: "a" and "r"
# # Problem statement
# # Create a program that saves expense amounts in expenses.txt and calculates the total and average of all saved expenses.
# # How to approach the solution
# # - Use float() because expense amounts can include decimals.
# # - Use append mode to save each new expense.
# # - Read all saved amounts using a loop.
# # - Use total as an accumulator.
# # - Use count to track how many expenses were read.
# # - Calculate the average only if count is greater than zero.


# def add_expenses():
#     amount=float(input("enter the amount :"))
#     with open("expenses.txt","a") as file:
#         file.write(str(amount) + "\n")


# def calculate_expense():
#     total=0
#     count=0
#     try:
#         with open("expenses.txt","r") as file:
#             for each_line in file:
#                 amount=float(each_line.strip())
#                 total+=amount
#                 count+=1
#         print("the amount added each time and total count of money added :",count)
#         print("total expenses:",total)
        
#         if count > 0:
#             print("Average expenses :",total/count)
#         else:
#             print("No expenses recorded :")
#     except FileNotFoundError:
#         print("the file does not exist ")


# add_expenses()
# calculate_expense()





# # Problem 5 — Contact Book
# # Level 2 · Searching and strings
# # File modes: "a" and "r"
# # Problem statement
# # Create a contact book that lets the user save a person's name and phone number. Then allow the user to search for a contact by name.
# # We'll store records in contacts.txt in this format:
# # How to approach the solution
# # 1. Ask for the contact's name and phone number.
# # 2. Save both values on one line, separated by a comma.
# # 3. Read the file line by line.
# # 4. Split each record into a name and phone number.
# # 5. Compare the saved name with the search name.
# # 6. Display the phone number if a match is found.



# def contact_book():
#     name=input("enter the contact name :").strip().title()
#     phone_number=input("enter the contact number :")

#     with open("contact book.txt","a") as file:
#         file.write(f"{name},{phone_number}\n")

#         print("contact saved...")

# def search_contact():
#     search_name=input("enter the name to seach :").strip().lower()
#     found=False

#     try:
#         with open("contact book.txt","r") as file:
#             for line in file:
#                 name,phone_number=line.strip().split(",",1)


#                 if name.lower() == search_name:
#                     print("name :",name)
#                     print("phone number",phone_number)

#                     found=True

#                     break

#         if not found:
#             print("the contact is not found in the file:")

#     except FileNotFoundError:
#         print("no contacts saved yet")

# contact_book()
# search_contact()      





# # Problem 6 — Quiz Score Manager
# # Level 3 · Functions and calculations
# # File modes: "w", "a", and "r"
# # This problem helps you understand when to use different file modes in the same program.
# # Problem statement
# # Create a quiz score manager with three operations:
# # 1. Start a new score file.
# # 2. Add another student's score.
# # 3. Display all scores and calculate the average.
# # How to approach the solution
# # - Use "w" when deliberately starting a new set of scores.
# # - Use "a" when adding a score to the existing records.
# # - Use "r" when displaying and analyzing scores.
# # - Use functions to separate the three operations.
# # - Use a loop to process each record and calculate the average.


# def students_score():
#     with open("quiz score file.txt","w") as file:
#         file.write("")
#     print(" A new score file is ready..")

# def add_score():
#     name=input("enter the student name :").strip().title()
#     score=float(input("enter the students score :"))

#     with open("quiz score file.txt","a") as file:
#         file.write(f"{name},{score}\n")

#     print("score is saved ..!")

# def display_score():
#     total=0
#     count=0

#     try:
#         with open("quiz score file.txt","r") as file:
#             for line in file:
#                 name,score=line.strip().split(",")
#                 score=float(score)
#                 print(name,":",score)

#                 total+=score
#                 count+=1

#             print("\ntotal score :",total)
#             print("\n total count :",count)

#             if count>=0:
#                 print("Average=",total/count)
#             else:
#                 print("no scores recorded yet")


#     except FileNotFoundError:
#         print("start a new score file first")


# students_score()
# add_score()
# add_score()
# display_score()





# # Problem 7 — Product Price Updater Using r+
# # Level 3 · Advanced file positioning
# # File mode: "r+"
# # Problem statement
# # Suppose product.txt contains:
# # Apple
# # Mango
# # Orange


# # You want to read the file and then replace its contents with an updated product list using the same file handle.
# # How to approach the solution
# # The "r+" mode lets you read and write without automatically clearing the existing file.
# # However, the file position matters:
# # 1. Open the existing file using "r+".
# # 2. Read the current contents.
# # 3. Move the file position back to the beginning with seek(0).
# # 4. Write the updated contents.
# # 5. Use truncate() to remove any leftover characters from the old content.


# def updated_products():
#     with open("products.txt","r+") as file:
#         old_content=file.read().strip()

#         print("\nThe old Products")
#         print("\n",old_content)


#         products=input("enter the upadated products seprated by commas :").split(",")

#         updated_content="\n".join(product.strip().title()
#                               for product in products) + "\n"
#         file.seek(0)
#         file.write(updated_content)
#         file.truncate()
# print("Products updated successfully!")

# def display_updated_content():
#     with open("products.txt","r") as file:
#         content=file.read()
#         print(content)
# updated_products()
# display_updated_content()




# Problem 10 — Binary File Copy Tool
# Level 4 · Practical file operations
# File modes: "rb", "wb", and optionally "rb+" or "wb+"
# Problem statement
# Create a program that copies a binary file, such as an image, into another file.
# For example:
# - Original file: photo.jpg
# - Copied file: photo_copy.jpg
# Your program should read the original bytes and write them into the new file.
# How to approach the solution
# 1. Ask the user for the original filename.
# 2. Open the original file using "rb".
# 3. Read the file contents as bytes.
# 4. Open the destination file using "wb".
# 5. Write the bytes to the destination.
# 6. Handle the case where the original file does not exist.


def copy_binary_file():
    source_name=input("enter the file name :").strip()
    destination_name=input("enter the destination file name :").strip()
    if source_name == destination_name:
        print("Source and destination must be different.")
        return
    try:
        with open(source_name,"rb") as source:
            data=source.read()

        with open(destination_name,"wb") as destination:
            destination.write(data)

            print("file copied successfully..!")
            print("Bytes copied :",len(data))

    except FileNotFoundError:
        print("the source file was not found")

copy_binary_file()