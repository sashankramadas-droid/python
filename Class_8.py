#Functions 
#We have two type of functions:
#1. Inbuilt function : which are already there in python. eg : input, print
#2. User defined function : create our own functions
#we store code in function and reuse  it whenever needed in code by calling the function
#Function increases reusability and reduce complexity
#Two types of functions :
#1. Parameter function : We pass variable inside () of the function. when we pass variable
# variable we call with the name parameter or argument. 

#2. Non parameter Function : wehn we pass no variable in ().

#
#---------------Parameter Function---------------------
#eg : if we have 4 players in game, the code for all is same except the small values eg : color, shape, animation..
#so insteda of creating new 4 functions we can just create 1 and pass the parameter or variables in that. Later when function is called 
#we replace those variables with actual values.



#-------------------------------Quiz app--------------------------

# 10 questions 
# user gets one point 

score = 0
def quiz(question, answer):
    user_answer=input(question)
    global score
    if user_answer.lower()==answer.lower():
         score += 1
         print("You got that correct")
    else:
        print("You got that wrong")

choice = int(input("Enter 1 for the capitals of countries. Enter 2 for the capitals of states : "))
while True:
    if choice==1:       
        Q_1 = quiz("What is the capital of the USA : ", "Washington, D.C" or "Washington D.C." or "Washington, DC" or "Washington DC")
        Q_2 = quiz("What is the capital of the United Kingdom : ", "London")
        Q_3 = quiz("What is the capital of France :  ", "Paris")
        Q_4 = quiz("What is the capital of Germany : ", "Berlin")
        Q_5 = quiz("What is the capital of Japan : ", "Tokyo")
        Q_6 = quiz("What is the capital of China ", "Beijing")
        Q_7 = quiz("What is the capital of India : ", "New Dehli")
        Q_8 = quiz("What is the capital of Canada : ", "Ottawa")
        Q_9 = quiz("What is the capital of Italy", "Rome")
        Q_10 = quiz("What is the capital of Mexico ", "Mexico City")
        break
    elif choice==2:
        Q_11 = quiz("What is the capital of California : ", "Sacramento")
        Q_12 = quiz("What is the capital of Texas : ", "Austin")
        Q_13 = quiz("What is the capital of Florida : ", "Tallahassee")
        Q_14 = quiz("What is the capital of New York : ", "Albany")
        Q_15 = quiz("What is the capital of Illinois : ", "Springfield")
        Q_16 = quiz("What is the capital of Pennsylvania : ", "Harrisburg")
        Q_17 = quiz("What is the capital of Ohio : ", "Columbus")
        Q_18 = quiz("What is the capital of Georgia : ", "Atlanta")
        Q_19 = quiz("What is the capital of Michigan : ", "Lansing")
        Q_20 = quiz("What is the capital of Washington : ", "Olympia")
        break
    else:
        print("Invalid please try again")




print(f"You score is : {score} out of 10")