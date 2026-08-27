#----------------------Opeartors---------------------
#1. Arthmetic operator :  +, -, *, /(get quotient), %(modulo or modulus)
#divide two numbrs and give as answer remiander, ** (power)
#2. Comparison : <, >, <=(less then or equal), >=(greater than or equal to),==(equal), !=(not equal)

a=3
b=4
print(a<=4) #True
print(b <= b) # True

#3. Logical : or (either), and(both), not(no)

print(a<b or a<2) #True
print(a<b and a<2) # False
print(not(a<b or a<2)) # False


#4. Assignment operator : +=, -=, *=, /=, %=, **=
#assign a value to variabke by adding number to it, subtracting number from it, multiplying number to it, dividing number to it...tting remainder of number to it, power of number to it. suv to it...

a=3
#Assign a value 6 to a by adding to it
a +=6
print(a) #9

a -=2
print(a) # 7

a *=3
print(a) # 21

#-----------------------------Question---------------------
"""
Guess the output
1. 7//2 = 1/49
2. 9>2 and 6<=6 = True
3. 8!=8 = False
4. 15%4  = .6
5. “3”+”3” = "33"
6. not (0<1) = False
7. 2 %2==0 or 3%2==0 = False
8. 5+8*2 = 21
"""