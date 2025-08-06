# ### 1. **Number Challenge: Odd Digit Sum Loop**
# Write a program that **takes a number** and **sums all its odd digits** (ignore even digits).
# - Example: `Number = 52713 → 5 + 7 + 1+3 =13

Number = 52713

sum1=0
for digit in str(Number):
    if int(digit) % 2 != 0:  
        sum1+= int(digit)  
                
print("Sum of odd digits:", sum1 ) 

print("----------------------------------------------------------------------------")

### 2. **String Puzzle: Reverse Vowels Only**
# Given a **string**, **reverse only the vowels** (a, e, i, o, u), keeping all other characters in the same place.
# - Example: `"hello"` → `"holle"`

string="hello"

vowels = "aeiouAEIOU"

# Extract vowels and reverse them
list1 = [ chr for chr in string if chr in vowels]
reversed_vowels = list1[::-1]

# reverse the vowels in the original string

result = ""
index1=0

for char in string:
    if char in vowels:
        result+=reversed_vowels[index1]
        index1+=1
    else:
        result+=char

print("Reversed Vowels String:", result)

print("----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")


### 3. **Boolean Twist: Alternate True/False Pattern**
# Write a loop that **prints** `True` and `False` **alternatively** for a given **length N**.
# - Example: `N = 5` → `True, False, True, False, True`

N = 5
for i in range(N):
    if i % 2 == 0:
        print("True", end=", ")
    else:
        print("False", end=", ")

print("\n----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")

### 4. **Decimal Calculation: Precise Average**
# Take **5 decimal inputs** from a user, and **print the average rounded to 3 decimal places**.

Number1= float(input("Enter first decimal number: "))
Number2= float(input("Enter second decimal number: ")) 
Number3= float(input("Enter third decimal number: "))
Number4= float(input("Enter fourth decimal number: "))
Number5= float(input("Enter fifth decimal number: "))

average = (Number1 + Number2 + Number3 + Number4 + Number5) / 5
print("Average of the numbers rounded to 3 decimal places:", round(average, 3))

print("----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")

### 5. **String + Loop: Find Double Characters**
# Write a program to find and print all characters that **appear twice in a row** in a string.
# - Example: `"bookkeeper"` → `["o", "k", "e"]`

string="bookkeeper"
list1=[]

for i in range(len(string)-1):
    if string[i]==string[i+1] and string[i] not in list1:
        list1.append(string[i])
        
        
print(list1)

print("----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")

### 6. **Condition Check: Special Divisibility**
# Take a number input and:
# - If divisible by **2 and 3** → Print `"FizzBuzz"`
# - If divisible by only **2** → Print `"Fizz"`
# - If divisible by only **3** → Print `"Buzz"`
# - Otherwise → Print `"None"


number=int(input("enter an number"))

if number%2==0 and number%3==0:
    print("FizzBuzz")
elif number%2==0 and number%3!=0:
    print("Fizz")
elif number%3==0 and number%2!=0:
    print("Buzz")
else:
    print("None")


print("----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")

### 7. **Decimal + Bool: Compare Two Decimals**
# Ask the user to input two **decimal numbers**.  
# Return `True` if the first is **strictly greater** than the second 
# **after rounding both to 2 decimal places**, else `False`.

numb1=float(input("Emter first decimal number \n"))
numb2=float(input("Emter second decimal number \n"))

num1=round(numb1,2)
num2=round(numb2,2)

def func(num1,num2):
    if num1>num2:
        return True
    else:
        return False
        
v=func(num1,num2)
print(v)

print("----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")

### 8. **String Pattern: Palindrome Checker (Ignore Case)**
# Take a string input and check whether it is a **palindrome**, **ignoring case sensitivity**.
# - Example: `"Racecar"` → True


pal = input("Enter a word: ").lower()

if pal == pal[::-1]:
    print("It's a palindrome word")
    result = True
else:
    print("It's not a palindrome")
    result = False

print("Result:", result)

print("----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")

### 9. **Number Trick: Missing Number Finder**
# Given a list of numbers from **1 to N** with **one number missing**, find the missing number.
# - Example: List = `[1, 2, 4, 5]` → Output: `3`

numbers = [1, 2, 4, 5]

def find_missing_number(numbers):
    n = len(numbers) + 1 #expected length of the list
    # The sum of the first n natural numbers is n*(n+1)/2
    total_sum = n * (n + 1) // 2
    actual_sum = sum(numbers)
    return total_sum - actual_sum   #The missing number 


missing_number = find_missing_number(numbers)
print("Missing number:", missing_number)

print("----------------------------------------------------------------------------")
print("----------------------------------------------------------------------------")

### 10. **Loop with Condition: Complex Counter**
# Loop from 1 to 50:
# - Print `"Div3"` if divisible by 3 but not 6.
# - Print `"Div6"` if divisible by 6.
# - Print the number itself otherwise.

for i in range(1,51):
    if i%3==0 and i%6!=0:
        print("Div3")
    elif i%6==0:
        print("Div6")
    else:
         print(i, end=" ")


