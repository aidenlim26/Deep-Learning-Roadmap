# Save two names to a text file
f = open("names.txt","w")
f.write("Aisha\n")
f.write("Ben\n")
f.close()


# Save two names to a text file
f = open("names.txt","r")
print(f.readline(), end="") #readline reads the first line
print(f.read(), end="")     # read consumes the remaining text
print(f.read(), end="")
f.close()


