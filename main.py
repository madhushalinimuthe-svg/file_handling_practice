with open("practice.txt","w") as file:
    file.write("I am an engineering 1st student\n")
    file.write("my name is MUTHE MADHUSHALINI\n")
    file.write("my aim is to participate in GSOC 2027\n")
    file.write("I WILL DO IT")
print("file created")
print("\nReading student details:")
with open("practice.txt","r") as file:
    data=file.read()
    print(data)
print("using append :")
with open("practice.txt","a") as file:
    file.write("I am learning file handling\n")
    file.write("soon I will learn to contribute to open source\n")
print("new details")
with open("practice.txt","r") as file:
    data=file.read()
    print(data)
print("\nusing readlines:")
with open("practice.txt","r") as file:
    data=file.readline()
    data=file.readlines()
    print(data)


