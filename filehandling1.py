




#6.isfile()

import os
fname=input("enter file name:")
if os.path.exists(fname):
    f=open(fname,"r")
    data=f.read()
    print(data)
    f.close()
else:
    print("file does not exist")    




#5.tell(),seek()

# f=open("test1.txt","r")
# data=f.read(4)
# print(data)
# print(f.tell())
# print("-------------")
# data=f.read(10)
# print(data)
# print("----------")
# f.seek(0)
# data=f.read(10)
# print(data)
# f.close()




#4.with statement

# with open("test1.txt","r") as f:
#     data=f.read()
#     print(data)
#     print("is file closed:", f.closed)

# print("is file closed:",f.closed)
# print("end of file")    



#3.read(),read(n),readline(),readlines()

# f=open("test1.txt","r")
# lines=f.readlines()
# print(lines)
# print(lines[2])

# f=open("test1.txt","r")
# data=f.read()
# print(data)
# data=f.read()
# print(data)
# f.close()





#2.append
# f=open("test1.txt","a")
# f.write("\nwhere are you?")
# f.write("\nI am at the market")
# f.close()





#1.write mode   -write()  writable()


# l1=["Python\n","Java\n","DA\n"]
# f=open("ListFile.txt","w")
# f.writelines(l1)
# f.close()

# f=open("test1.txt","w")
# f.write("Hello, World!\n")
# f.write("good morning")
# f.write("how are you?")
# f.read()  error
# f.close()


#properties of file object

# f=open("test1.txt","w")
# print("name of the file:",f.name)
# print("mode:",f.mode)
# print("Is the file for reading:",f.readable())
# print("Is the file for writing:",f.writable())
# print("Is the file closed:",f.closed)
# f.close()
# print("-----------")
# print("Is the file closed:",f.closed)




# f=open("test2.txt","x")
# f.close()


# f=open("Test1.txt","w")
# f.write("hello everyone\n")
# f.write("how are you")

# f.close()


# f=open("Test1.txt","r")
# f.close()