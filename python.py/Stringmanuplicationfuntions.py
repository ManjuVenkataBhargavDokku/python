a="Ramachandra"
b="   College of"
c="ENGIONEERING  "
d="manju27"
e="hi how are you ??"
print(len(a))
print(a.strip())#removes overall empty space 
print(b.lstrip())#removes left side empty space
print(c.rstrip())#removes right side empty space
print(a.isalpha()) #only alphabets 
print(d.isalnum()) # both numbers and alphabets 
print(a.islower())#it checks the condition if sentence is lower cases or not 
print(a.isdigit())##it checks the condition if sentence is digit or not
print(a.isupper())#it checks the condition if sentence is upper cases or not
print(d.upper())#converts the lower case alphabets to upper case 
print(c.lower())#converts the upper case alphabets to lower case 
print(e.capitalize())#converts only first letter capital
print(e.title())#converts every first alphabet in a sentence
print(d.startswith("27"))
print(d.endswith("27"))