#random password generator
import random
import string

pass_len = int(input("Enter length of password: "))
charValues = string.ascii_letters + string.digits + string.punctuation

#list comprehension[function for i in range(n)]
#can be used in the place of executated code
# password = "".join([random.choice(charvalues) for i in range(pass_len)])
password = ""
for i in range(pass_len):
   password += random.choice(charValues)

print("Your random password is :", password)
