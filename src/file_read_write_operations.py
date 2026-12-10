# # writing a file


# file=open("notes.txt","w")
# file.write("python is easy to learn.")
# file.write("python is very simple.")
# file.close()


# file=open("notes.txt","w")
# file.write("python is easy to learn.\n")
# file.write("python is very simple.\n")
# file.close()

# # reading the existing file 

# file=open("notes.txt","r")
# content=file.read()
# print(content)
# file.close()


# # writing a file with ( with method)

# with open("sample.txt","w") as file:
#     file.write("my name is shaik mohammed tousif.")
#     file.write("\nAppending a new line of text.")

# # while we are using the with method it is not necessary to close a file because with automatically closes 
# # a file

# with open("sample.txt","r") as file:
#     content=file.read()
#     print(content)




# # appending a file

# with open("sample.txt","a") as file:
#     file.write("\nhe is a good knowledge and skill containing person.")
#     file.write("\nAppending a new line of text.")
#     with open("sample.txt","r") as file:
#         content=file.read()
#         print(content)



#Understanding read(), readline(), and readlines()

# these three methods are essential for reading the file contents

with open("sample.txt","r") as file:
    content=file.read() # here this read operation reads all the content which present in the file
    print(content)

with open("fruits.txt","w") as file:
    file.write("apple")
    file.write("\nbanana")
    file.write("\nmango")
    file.write("\nwatermelon")

with open("fruits.txt","r") as file:
    # print(file.read())  
    
    print(file.readline())
    print(file.readline())

    print(file.readlines())