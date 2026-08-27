'''*
**
***
****
*****

*****
****
***
**
*

1
12
123
1234
12345'''

stars=0
while stars<=5:
    print("*" * stars)
    stars += 1

stars=5
while stars>=0:
    print("*" * stars)
    stars -= 1

for j in range(1, 6):
    for i in range(1, j+1):
        print(i, end="")
    print()
    






