# Level - 1

# #1) personal note saver

# note=input("enter your note :")
# with open("note.txt","w") as file:
#     file.write(note)
# print("Your note saved succesfully..")


# #2) read your saved notes
# # Problem: Read the contents of notes.txt and display them.

# try:
#     with open("note.txt","r") as file:
#         content=file.read()

#     print("your saved note ")
#     print(content)

# except FileNotFoundError:
#     print("no saved note . please check or create the note first.")





#3) aily Journal — Add New Notes

# # Problem: Ask the user for a journal entry and add it to journal.txt without deleting old entries.

# # here we first creating the file with enteries
# entry=input("enter your enteries :")
# with open("journal.txt","a",) as file:
#     file.write(entry+"\n")
    
    
# print("your jounral entry is successfully entered..!")




# level -2 Strings, Lists, and Loops

## 4) Word Counter
# Real-life situation: You want to find the total number of words in a saved paragraph.
# Problem: Read paragraph.txt and count the words.

# with open("journal.txt","r") as file:
#     content=file.read()

#     words=content.split()
#     total_words=len(words)
#     print("\nthe total words in a journal file is : ",total_words)




# # #5) Search for a Student Name
# # Real-life situation: A teacher has a saved list of students and wants to check whether a particular student is registered.
# # Problem: Search for a name in students.txt.


# search_name=input("enter the student name : ").strip().lower()
# found=False
# with open("students_name.txt","r") as file:
#     for each_line in file:

#         student= each_line.strip().lower()

#         if search_name==student:
#             found=True
#             break
# if found==True:
#     print("student is prsent in list")
# else:
#     print("student not found")




# # 6. Shopping List Reader

# # Real-life situation: You save shopping items in a file and want to display them one by one.
# # Problem: Read shopping.txt and print each item with a number.
# with open("shopping_list.txt","r") as file:
#     items=file.readlines()

#     for i in range(len(items)):
#         print(i+1,items[i].strip())
    




# level -6 Conditions and Calculations

# # Problem 7. Expense Calculator

# # Real-life situation: You save your daily expenses and want to calculate the total amount spent.
# # Problem: Read numerical amounts from expenses.txt and calculate their sum.


# total=0
# with open("expenses.txt","r") as file:

#     for each_line in file:
#         amount=float(each_line.strip())   #File contents are read as strings. For example, "100\n" is text, not a number.
#         total=total+amount 
# print("the total expense : ",total)



# Problem 8. Student Marks Analyzer

# Real-life situation: 
# A teacher stores students' names and marks and wants to count how many students scored at least 80.
# Problem: Read marks.txt, where each line contains a name and marks separated by a comma.

count=0
with open("students_marks.txt","r") as file:
    for line in file:
        names,marks=line.strip().split(",")
        marks=float(marks)

        if marks >=80:
            print(names,"scored :",marks)
            count=count+1
print("\nthe total students who got more than 80 marks are :",count)