import os
print(os.getcwd())

#2.changedirectory


#3.remove directory
# os.rmdir("shaurya/python")
# os.removedirs("mydir/myfiles")

#4.rename
# os.rename("fortune/dango","fortune/dango1")

#5.walk

for dirpath, dirname, filenames in os.walk("."):
    print(dirpath)
    print(dirname)
    print(filenames)
    print("------------------------------")


#1.create directory
# os.mkdir("Shaurya")
# os.makedirs("shaurya/python")
# os.makedirs("fortune/dango")
# os.mkdir("fortune/python")
# os.makedirs("mydir/myfiles")
