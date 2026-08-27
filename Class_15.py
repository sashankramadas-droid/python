#------------------------ Exceptional Handling -----------------------------
# Exceptional Hanlding menas handling exceptional error using try and except. 
# Exceptionald errors are those errors which are not the syntax errors but unexpected happens and due to 
# whcih the program stops but te code is correct 
# Examples : file not found, zero division error, Database query error(not able to get the data),  
# class not found error, type error, array out of index(tryig to get tj adat whcih does not exist), Modulenotfounderror, 
# EO error (no input as given), memoryerror, internet issue. 

# most of the error are from user side he has give wrong input or memory issue. So we cannot stop these errors from coming 
#so we use try and excpet to handly these error. 

# so in try we put the code whcih might craete a issue, if it works its good, but if it does not work, it gpes to except
#and whatever is writen in except taht gets exceuted.

#Benefit of try and except :
#1. Rather than showing big error message we show a simple whcih is given in except
#2. so with this if there is issue in one the whole program does not stops


"""
a=3
b=0
print(a/b)

shows error

"""


try:
    a=3
    b=0
    print(a/b)

except:
    print("plaeese try again")

print("hello")

#array out of index. 
try:
    list1 = [5, 6, 7, 8]
    print(list1[4])
except:
     list1 = [5, 6, 7, 8]
     print(list1[3])