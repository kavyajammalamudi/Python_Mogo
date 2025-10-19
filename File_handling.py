# File handling:

# The file handling plays an imp role when the data needs to be stored permanently into the file.

# file operations:
# open file
# read or write
# close

# >>>opening a file:
# pytho provides an open() funtion that accepts two arguments,file name and the access mode in which the file is accessed.

# syntax:open(file_path,access_mode)
# example:open("demofile.txt","r")------in note pad write a text and save in desktop then and to open in the pytho.



# four different methods for opening a file:

# "r"--read--default value.opens a file for reading,error if the file does not exist.
# "a"--append--opens a file for appending,creates the file if it does not exist.
# "w"--write--opens a file writing,creates the file if it does not exist
# "x"--create--create the specified file,returns an error if the file exist.


#File handling in python:
#File handling in python allows us to create,read ,write, and delete files
#we use the built-in open() function for this
#syntax:

# file = open("filename","mode") 

#file modes:

#"r"--read(default,error if file doesnt exit)
#"w"--write(creates new file or overwrites existing)
#"a"--Append(adds data to file,withou)
#"x"--create(error if file already exists)
#"b"--binary mode(eg:..images,videos)
#"t"--text mode(default)

#writing to a file

#open file in write mode
# f=open("write_mode.txt","w")
# f.write("Hello,this is kavyasaketh")
# f.write("learning file handling")
# f.close()

#reading froam afile
# f=open("write_mode.txt","r")
# content = f.read()#read entire file
# print(content)
# f.close()


#appending data
# f = open("write_mode.txt","a")
# f.write("\nadding another line using append mode")
# f.close()


#Using with automatically closes the file

# with open("write_mode.txt","r") as f:
#     print(f.read())
    
# #reading specific bytes
# with open("write_mode.txt","r") as f:
#     print(f.read(10)) #reads first 10 characters
    
    

#Important file handling problem statements 
#befor reading previously the file should be present so i am creating example.txt file

f = open("example.txt","w")
f.write("hello world")
f.write("\nwelcome")
f.close()

#read a file and count the number of lines

with open("example.txt","r") as f:  #open file in read mode
    lines = f.readlines()  #read all lines into a list
    print("number of lines:", len(lines))  #length of line = number of lines
    

#count number of words
with open("example.txt","r") as f:  #open file
    text = f.read()  #read entire file as string
    words = text.split() #split string into words
    print("number of words:", len(words))  #count words
    
#word frequency

from collections import Counter
with open("example.txt","r") as f: #open file
    words = f.read().split()  #split into words
    freq = Counter(words) #count frequency using counter
    print(freq) #print dictionary of word counts
    

#find longest word
with open("example.txt","r") as f: #open file
    words = f.read().split()#get all words
    longest = max(words,key=len)
    print("longest word:",longest)
    
    
#copy content to another file

with open("example.txt","r") as src,open("copy.txt","w") as dest:
    for line in src:       #loop through each line in source
        dest.write(line)   #write to destination file
        
        
#reverse file content

with open("example.txt","r") as f:
    content = f.read()   #read file content
with open("reversed.txt","w") as f:
    f.write(content[::-1])  #write reversed string
    
    
    
#read csv file

# import csv
# with open("data.csv","r") as f:  #open csv file  #previously csv file show be their with u but here i not uploaded
#     reader = csv.reader(f)   #create reader object
#     for row in reader:   #loop through rows
#         print(row)  #print each row(list)
        
        
#write dic to json

import json
data = {"name": "kavya","age":25,"skills": ["python","AWS","DevOps"]}
with open("data.json","w") as f:  #open json fle in write mode
    json.dump(data,f,indent=4)  #write dic as jsonwith indentation
    
    
#read json into dict
import json
with open("data.json","r") as f:
    data = json.load(f)   #load jjson into python dic
print(data["name"],data["skills"]) #access dic values 

#infini training notes

#example:1
file1 = open("hello.txt","w")
file1.write("hie")      # writes the string "hie" into the file
file1.write("\nhello")  # writes a newline (\n) and then "hello"
file1.close() 

#example2:
file2 = open("hello.txt","r")
print(file2.read())
file2.close()

#difference between readline and read

#readline():  we can return only 1st line
#read(): prints all the data in the file

#write a python code to read the contents of text from the hello.txt and display on the screen
file = open("hello.txt","r")
print(file.read())

#or
file_path = "hello.txt"
with open(file_path,"r")  as file:
    message = file.read()
    print(message)
    
#write a py program to take user input and write it to a new text file names out.txt
file_path = "output.txt"
with open(file_path,"w") as file:
    print(file.write(input("enter first name:")))
    print(file.write(input("enter second name:")))


#here jst i a reading the file whicch i have create dabove    
file = open("output.txt","r")
print(file.read())

#write code to read data from csv file named data.csv and display it in tabular form

#execute this on colab: download weeklyday file

import csv
import pandas as pd
data = pd.read_csv("weeklyday.csv")
print(data)

##or
import csv
file_path = "da.csv"
with open(file_path,"r") as file:
    content = csv.reader(file)
    for line in content:
        print(line)
        


#write a py program to read data from json file named json.csv and display

import json
#open the json file
with open(json.csv,"r") as file:
    #load json data from file
    data = json.load(file)
print(data)


#assignment 23-08-2025



# How do you open a file in Python and read its content?
f = open("example.txt", "r")   # Open file in read mode
print(f.read())                # Read full content
f.close()                      # Close file

# 3. Difference between read(), readline(), and readlines()?

# read() → Reads entire file (as string).

# readline() → Reads one line at a time.

# readlines() → Reads all lines into a list.

f = open("example.txt", "r")
print(f.read(10))       # first 10 chars
print(f.readline())     # first line
print(f.readlines())    # list of all lines
f.close()

# 4. How can you write data into a file using Python?
f = open("output.txt", "w")   # Write mode
f.write("Hello World\n")
f.writelines(["Line1\n", "Line2\n"])  # Multiple lines
f.close()

# 5. Difference between 'w', 'a', and 'x' modes?

# "w" → Overwrites file (creates new if not exists).

# "a" → Appends data without overwriting.

# "x" → Creates new file, error if exists.

# 6. How do you close a file in Python, and why is it important?

# Use f.close() → releases system resources & ensures data is saved.

# Without closing, file may remain locked or unsaved.

# 7. What is the use of the with statement in file handling?

# Auto closes file → no need to call close().

with open("example.txt", "r") as f:
    print(f.read())
# File auto-closed here

# 8. How do you check whether a file exists before opening it?
import os
if os.path.exists("example.txt"):
    f = open("example.txt", "r")
    print(f.read())
    f.close()

# 9. Difference between binary mode 'b' and text mode 't'?

# 't' → Text mode (default, string operations, handles newline automatically).

# 'b' → Binary mode (raw data, images, videos, no newline conversion).

# 10. How can you read and write binary files in Python?
# Reading binary (image)
with open("image.jpg", "rb") as f:
    data = f.read()

# Writing binary
with open("copy.jpg", "wb") as f:
    f.write(data)

# 11. How do you move the file pointer using seek() and tell()?
f = open("example.txt", "r")
print(f.tell())       # Current position
f.seek(5)             # Move pointer to 5th byte
print(f.read(10))     # Read next 10 characters
f.close()

# 12. How do you delete or rename a file?
import os
os.rename("old.txt", "new.txt")   # Rename file
os.remove("new.txt")              # Delete file

# 13. How do you handle exceptions while performing file operations?
try:
    f = open("missing.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("File not found")
finally:
    print("Operation complete")

# 14. What happens if you try to open a non-existing file in 'r' mode?

# Raises FileNotFoundError exception.

# 15. How can you copy contents of one file to another?
with open("file1.txt", "r") as f1, open("file2.txt", "w") as f2:
    for line in f1:
        f2.write(line)

# 16. How can you read a file line by line without loading whole file?
with open("example.txt", "r") as f:
    for line in f:        # Reads one line at a time
        print(line.strip())

# 17. Difference between absolute and relative file paths?

# Absolute path → full path ("C:/Users/Kavya/Desktop/file.txt")

# Relative path → relative to current directory ("./file.txt").

# 18. How do you work with CSV files?
import csv

with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# 19. How can you check the current position of the file cursor?
f = open("example.txt", "r")
print(f.tell())   # Shows current pointer position
f.close()

# 20. Difference between os and shutil modules?

# os → basic file/directory operations (delete, rename, check path).

# shutil → advanced operations (copy, move, archive files).

import shutil
shutil.copy("file1.txt", "backup.txt")   # Copies file

