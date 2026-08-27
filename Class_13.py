#The three different multi data types: list, tuple, dictionary
#list is a data type which is used to add infinite data in it. It is mutible. It can be changed throught the code using functions like append, insert, etc.
#Tuple is a constant. It is immutable(cannot be changed)

#-------------------List-----------------------------
#List is where we can store lot of data. The data inside that is mutable
#we use functions like append(), pop() to add or delete the data. [] is used. 
#infinite data. Index value is position number begins from zero

list1=[12, 89, 67, 45, 23, 56, 78, 90]
print(list1)

print(list1[3])

#---------------Functions-------------

#1. append() : add data from end

list1.append(66)
print(list1)

#pop removes last item and index value if mentioned that item 
list1.pop(1)

print(list1)

#len(), min(), max(), sum(), count(), index(), remove()
print(len(list1))# Prints the length of the list
print(min(list1))# Prints the minimum value of the list
print(max(list1))# Prints the maximum value of the list
print(sum(list1))#Prints the sum of all the integer values in the list
print(list1.count(66))# Prints the number of times 66 is present in the list
print(list1.index(66))# Prints the index value of the first appearance of 66 in the list
list1.remove(66)# Removes the first appearance of 66 in the list
print(list1)

#sort()
#reverse()
#clear() empty list

a=tuple(list1)
print(a)

#--------Tuple-------------
# Tuple is immutable  do not chnage. infinite data. Index value to access data
#()
#list(), min(), max(), sum(), count(), index(), len()

#Tuple will not change make it secure in case if anyone by chance tries to chnage it
#tuple is fast and list is slow
#------------------------Dictonary-----------
#Dictonary has keys and value in them. keys meaning of the data.
#value can be accssed through keys 

#syntax :
#dictonaryname={
#'keyname' :'value',
#}

dict1={
    'marks':100,
    'age':77,
    3:88,
    4:57
}
#access items thrugh keys
print(dict1['age'])

#various Functions dictonary:
#1. add data to dictonary or update

dict1.update({'name' :"hello"})
print(dict1)

dict1.update({'age': 100})
print(dict1)


#2.pop() : delete an key value pair

dict1.pop('age')
print(dict1)

#3.popitem() : deletes last item dictonary

dict1.popitem()
print(dict1)


#4. keys(): returns all keys 

print(dict1.keys())

#5. values() : returns all values

print(dict1.values())


#6. clear() : clear is to clear teh dictonary but dictonary is there

dict1.clear()
print(dict1)

#7. del : deletes dictonary 
del dict1


dict2={
    'marks':100,
    'age':77,
    3:88,
    4:57
}

#8. len : gives length of dictonary
print(len(dict2))


#9. get () gets  value without showing if the keys does not exist
print(dict2.get('name')) # None will return


#print(dict2['name']) # error

#10.copy() copy of dictonary
dict11=dict2.copy()
print(dict11)


#-------------for loop on dictonary---------
#to get all keys nad values
#i retyrn keys nad x will give values. items give bith

for i, x in dict2.items():
    print(i,":", x)

for i in dict2.values():
    print(i)


for i in dict2.keys():
    print(i)



#-----------------------------Nested list, tuple, dictonary-----------------
#Nested means when list isnide tuple, list inside dicronary, dictonary inside list or tuple, list isnide inside, 
#tupel inside tuple....


l=[12, 267, 89, (67, 56, {'name' :'jj', 'date':'56', 'marks':[67, 66]})]

#print 66

print(l[3][2]['marks'][1])

#mew list means new index value, same for tuple 
a=[12, 89, [90, 78]]

#print 78
print(a[2][1])








