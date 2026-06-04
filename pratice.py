"""
numbers = [12,13,14,32,23,75]

largest = float("-inf")
second = 0

for i in numbers:
    if i > largest:
        second = largest 
        largest = i
    elif i > second and i != largest:
        second = i

print(second)
"""

#==================================================

'''
text = "Python is easy is and python is powerful" 
text = text.lower()
textLi = text.split()
freq = {}

for i in textLi:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

highValue = 0
highKey = None

for key , value in freq.items():
    if value > highValue:
        highValue = value
        highKey = key

print(highKey,":",highValue)
'''

#==================================================

'''
def isPrime(x):
    if x < 2:
        print("Enter A No Above 2")
    else:
        for i in range(2,x):
            if x%i == 0:
                print("Not Prime")
                break
        else:
            print("Prime")

try: 
    isPrime(int(input("Enter Your Number: ")))
except:
    print("You Must Have Entered An Invalid Value")

'''

#======================================================


'''
data = {"A": 45,
         "B": 78,
           "C": 88,
             "D": 62} 
for key , value in data.items():
    if value >= 60:
        print(key)
'''

#======================================================

'''
li=[]

with open("data.txt", "r") as file:
    for i in file:
        try:
             i = int(i)
             li.append(i)
        except:
            pass
        
print(li)
total = sum(li)
print(f"Sum of all number is: {total}")
'''

#======================================================