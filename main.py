# Write a Python program that can calculate and return the total number of lines present inside a file. 
# First, you would be required to read the contents of the file.

file = open("codingal.txt", "r")

for line in file.readlines():
    s = line.split(".")
    print(s)