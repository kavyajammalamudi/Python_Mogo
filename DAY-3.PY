# Sample string
s = "  Hello, World!  "
print(repr(s))  # shows whitespace -> '  Hello, World!  '(developer/debugging output (shows hidden characters like spaces, escape)

# Basic
print(len(s))            # 16
print(s[2])              # 'H'  (0:' ', 1:' ', 2:'H')
print(s[-1])             # ' ' (last char is space)
print(s[2:7])            # 'Hello' (slice)
print(s[:5])             # '  He' (start defaults to 0)
print(s[2:])             # 'Hello, World!  '
print(s[::-1])           # reverse string

# Trim whitespace
print(s.strip())         # 'Hello, World!'  #removes white spaces from both ends
print(s.lstrip())        # 'Hello, World!  '
print(s.rstrip())        # '  Hello, World!'

# Case conversion
t = "python Programming"
print(t.upper())         # 'PYTHON PROGRAMMING'
print(t.lower())         # 'python programming'
print(t.title())         # 'Python Programming'
print(t.capitalize())    # 'Python programming'
print("aBc".swapcase())  # 'AbC'

# Searching
print(s.find("World"))   # 9 (index) or -1 if not found
# s.index("x") would raise ValueError if not found
print(s.count("l"))      # 3

# Replace (returns new string)
print(s.replace("World", "Universe"))  # '  Hello, Universe!  '

# Split / Join
words = s.strip().split(",")           # ['Hello', ' World!']
print(words)
print(" - ".join(["kavya"]))       # kavya

words = "applebannana"
print(words.split("apple"))              # [['','bannana']]

# Starts/ends and character tests
print(s.strip().startswith("Hello"))   # True
print("123".isdigit())                 # True
print("abc".isalpha())                 # True
print("abc123".isalnum())              # True

# Formatting
name = "Kavya"; age = 25
print("Name: {}, Age: {}".format(name, age))
print(f"Name: {name}, Age: {age}")     # f-string (Python 3.6+)

#reverse
st = 'helloworld'
print(''.join(list(reversed(st))))  # 'dlrowolleh'
print(st[::-1])                # 'dlrowolleh' (another way to reverse)

#sort the words in as string
sentence = "hello 123 world mogo thub & pyhton"
words = sentence.split()
print(words) # ['hello', '123', 'world', 'mogo', 'thub', '&', 'pyhton']
words.sort()  # sorts in place
print(words) # ['&', '123', 'hello', 'mogo', 'pyhton', 'thub', 'world']

#find the longest word in a sentence
sentence = "hello 123 world mogo thub & mogomantra"
words = sentence.split()
longest_word = max(words, key=len)  # 'mogomantra'

print(f"The longest word is: {longest_word}")  # The longest word is: mogomantra
# find the shortest word in a sentence
shortest_word = min(words, key=len)  # '&'

print(f"The shortest word is: {shortest_word}")  # The shortest word is: &
# find the word with maximum vowels in a sentence
def count_vowels(word):
    vowels = "aeiouAEIOU"
    return sum(1 for char in word if char in vowels)# list comprehension to count vowels
def word_with_max_vowels(sentence):
    words = sentence.split()
    return max(words, key=count_vowels)
sentence = "hello 123 world mogo thub & mogomantra"
max_vowel_word = word_with_max_vowels(sentence)  # 'mogomantra'
print(f"The word with maximum vowels is: {max_vowel_word}")  # The word with maximum vowels is: mogomantra

# find common characters in two strings

st1 = 'helloworld'
st2 = 'hai ho how'
cst = ''


for ch in st1:   # Iterates over each character in st1
  if( ch in st2):  # Checks if that character also exists in st2
    cst = cst + ch  # If yes, adds it to cst


print(' Common characters =  ', cst)

# identify common characters,
# remove duplicates

st2 = 'hai ho how'
st1 = 'helloworld'
cst = ''


for ch in st2:  # Iterate over each character in st2
  if(ch in st1):          # Check if character is also in st1
    if(ch not in cst):    # Also check if it's not already added
      cst = cst + ch      # If both conditions are true, add to cst

print(' Common characters =  ', cst)

#List of characters in a string
st = 'hello world'
lst = list(st)
print(lst)  # ['h', 'e', 'l', 'l', 'o', ' ', 'w', 'o', 'r', 'l', 'd']

#how to check given element in the list
list =['k','a','v','y','a']
if 'k' in list:
    print("k is present in the list")
else:
    print("k is not present in the list")  # k is present in the list

#or

ele = input("enter value to element to check:")
print(ele in list)  # True if ele is in list, else False

#or
list2 = ['1', '2', 'v', 'y', 'a']
ele = input("Enter a value to check: ")
if ele in list2:
    print(f"{ele} is present in the list")
else:
    print(f"{ele} is not present in the list")
    
ele=int(input('enter element..')) # linear search
ls=[24,35,-78,67,34]



