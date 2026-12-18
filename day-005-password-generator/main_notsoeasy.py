#Hard Version : letters, symbol and numbers are generated randomly here
#Add the lists together
nr_password = int(input("What should be the length of the password: \n"))
combine = letters + numbers + symbols
random.shuffle(combine)
password = combine[:nr_password]
print("".join(password))
