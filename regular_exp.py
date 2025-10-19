# import re # re is the module to import
# 2. Basic Patterns (Metacharacters)
# Pattern	Description	Example Match
# .	Any character except newline	a.c matches "abc", "axc"
# ^	Start of string	^hello matches "hello"
# $	End of string	world$ matches "my world"
# *	0 or more repetitions	go* matches "g", "gooo"
# +	1 or more repetitions	go+ matches "go", "gooo"
# ?	0 or 1 repetition	go? matches "g", "go"
# {n}	Exactly n repetitions	a{3} matches "aaa"
# {n,m}	Between n and m repetitions	a{2,4} matches "aa", "aaa"
# []	Any character in the set	[abc] matches "a", "b"
# [^]	Any character not in the set	[^abc] matches "d"
# `	`	OR operator
# ()	Grouping	(ab)+ matches "ab", "abab"

# 3. Special Sequences
# Sequence	Description
# \d	Digit (0-9)
# \D	Non-digit
# \w	Word character (a-z, A-Z, 0-9, _)
# \W	Non-word character
# \s	Whitespace (space, tab, newline)
# \S	Non-whitespace
# \b	Word boundary
# \B	Non-word boundary


#These are the common methods  in re module:

#re.match()

import re
result = re.match("Hello", "Hello world")
print(result.group())

#re.search()
result = re.search("world","Hello world")
print(result.group())

#re.finall()
result = re.findall("\d+","my number is 1234 and 5678")
print(result)

#re.sub() #substitutes matching
result = re.sub("\d+","###","phone: 1234")
print(result)

#re.split()
result = re.split("\s+", "python is fun")
print(result)

#validate email
pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
email = "abc@example.com"
if re.match(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")
    
    

#validate mobile number(indian format)
import re
phone = "9876543210"
pattern = r'^[6-9]\d{9}$'

if re.match(pattern, phone):
    print("Valid Mobile Number")
else:
    print("Invalid Mobile Number")
    

#strong password validation
password = "Kavya@123"
pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'

if re.match(pattern, password):
    print("Strong Password")
else:
    print("Weak Password")
    


#extract hashtags from a tweet   
tweet = "Loving #Python #MachineLearning #AI"
hashtags = re.findall(r'#\w+', tweet)
print(hashtags)



#extracts dates
text = "My DOB is 07-08-2025 and exam is on 15/09/2025"
dates = re.findall(r'\b\d{2}[-/]\d{2}[-/]\d{4}\b', text)
print(dates)

#extracts all numbers from a text
text = "there are 12 monkeys in 3 trees"
numbers = re.findall(r'\d+',text)
print(numbers)


#validate user name
username = "kavya123"
pattern = r'^[a-zA-z0-9_]{4,12}$'
if re.match(pattern,username):
    print("valid username")
else:
    print("invalid username")
    
#extract urls from text
text = "Visit https://www.google.com and http://openai.com"
urls = re.findall(r'https:/[^\s]+', text)
print(urls)


#split sentences into words
sentence = "hello, how are you doing?"
words = re.findall(r'\b\w+\b', sentence)
print(words)

#check if string is a valid ip address
ip = "192.268.1.1"
pattern = r'^(\d{1,3}\.){3}\d{1,3$}'
if re.match(pattern,ip):
    print("valid ip")
else:
    print("invalid ip")
    
    
#how to find how many digits in a string
string = "hello1234"
digit_count = 0
for ch in string:
    if (ch.isdigit()):
        digit_count = digit_count+1
print("number if digits:", digit_count)




st = '765 hello 9876 good *&^^ 12 morning 567 hi *3045&'


import re
print(re.compile('\d').findall(st))
# only any single digit

print(re.compile('[0-4]').findall(st))
# checks for only 0,1,2,3, 4


print(re.compile('[4-6]').findall(st))
# checks for only 4,5,6


print(re.compile('\w').findall(st))
# alpha, digits


print(re.compile('[a-z]').findall(st))
# only alphabets



st = ''' holidays list 1     jan  2025 new year 14   Jan Sankranthi  26 Jan Republic
7     mar   2045 Uagadi  7  sep  dussear   14   2030  nov diwali   25  Dec xmas

my email id   genaitech24@gmail.com   office number hello@yahoo.in
954 224 9953   my number   office number 970 557 7355
'''

print(re.compile('\d').findall(st))
# only digits


# only days
print(re.compile('\d+').findall(st))


# day and month
print(re.compile('\d+\s+\w+').findall(st))

# year
print(re.compile('\d\d\d\d').findall(st))


# year
print(re.compile('\d{4}').findall(st))


# phone number or credit card number
print(re.compile('\d\d\d\s\d{3}\s\d{4}').findall(st))



# onle email ids
print(re.compile('\w+@\w+.\w+').findall(st))

#\w alpha, digits, NO Special characters






