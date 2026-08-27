#-----------------File Handling------------------------
# File Hanlding means  program performs operations in files such as 
# open, read, write, copy, move, make a new file, folder... and many more.
# without  having to do anything manually, its done with functions.

# libraries : os, shutil

import os 
import shutil

#read the data 

file=open("yay.txt", "r")
#r is abbreviation used o read
#read() function helps  us to read data in file 

print(file.read())
file.close()

# write the data
file1=open("yay.txt", "a")
#" W" replace he data. a adds tha data
#write() to write what data we want to write 
file1.write("hello this is good")
file1.close()

file1=open("yay.txt", "r")
print(file1.read())
file1.close()


#to copy data from oe file to another 
#shutil.copy("yay.txt", "YEP.txt")
#ile2=open("YEP.txt", "r")
print(file2.read)

#to move data from  one to another deletes previosu file
shutil.move("yay.txt", "YEP.txt")

# delete file 

#os.remove("yay3.txt")

#get current working directory
print(os.getcwd())

#list the files of folder , copy the folfer path
print(os.listdir(os.getcwd()))

#craete new folder
'''os.mkdir("h")'''

#remove folder
'''os.rmdir("h")'''

#rename file
'''os.rename('YEP.txt', 'yeeeeeppp.txt')

#file exist TRUE 
IsItReal = os.path.exists("yeeeeeppp.txt")
print(IsItReal)'''

#readline() reads one line from file and no of lines want call raedline that many times

a=open("yay3.txt","r")
print(a.readline())
for i in range(2):
    print(a.readline()) # radd first 2 lines

a.close()
#readlines() all lines return list and we can read specific 

a=open("yay3.txt", 'r')
aa=a.readlines()
print(aa[1]) # reads line  index value( index value  0 starts)
a.close()

a=open("yay3.txt", 'r')
a=a.read()
#is yes exist in a file 
if 'yes' in a :
    print("yes")

#count() to count how many tiems 
print(a.count('yes'))



